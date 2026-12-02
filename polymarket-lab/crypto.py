"""
crypto_model: Polymarket's daily crypto price ladders against an options-style model.

Every day Polymarket opens, for Bitcoin, Ethereum, Solana and XRP, a ladder
"Bitcoin above ___ on December 4?" (one market per strike) and a set of
ranges "Bitcoin price on December 4?". Both settle on Binance's 1-minute
candle closing at 12:00 New York time on that day, which is the market's end
time. That is a plain digital option, which options traders price with a
textbook formula from today's price and how much the coin usually moves:

    chance of ending above K = N((ln(S/K) - vol^2 * T / 2) / (vol * sqrt(T)))

S is the coin's price now (Coinbase), T the years left, vol the yearly
volatility: Deribit's DVOL index for Bitcoin and Ethereum (the volatility its
options are priced at), and for Solana and XRP the volatility of the last
7 days of hourly prices. A range is the difference of two "above" chances.

Research behind it: an arXiv study (2026) found Polymarket's Bitcoin "above"
prices running about 6 points above the chances implied by options, and a
talk comparing Polymarket with derivatives found the biggest gaps early in a
ladder's life. Our check on 424 ladders (10 Oct - 1 Dec 2026, hourly
midpoints, only hours where an event's prices were coherent) found the model
no better than the market on average, but where the two disagreed by 7 cents
or more, buying the model's side paid about +15% to +25% per $1 one to three
days out. Midpoints are not asking prices, so the live record decides.

The rule buys the side the model rates at least MARGIN above its asking
price (paying at most the model's chance minus MARGIN), one market an event.
"""
from __future__ import annotations

import math
import re
import time

import pmapi

COINS = {"Bitcoin": "BTC", "Ethereum": "ETH", "Solana": "SOL", "XRP": "XRP"}
DVOL = {"BTC", "ETH"}  # coins with a Deribit volatility index; the rest use their own recent moves
MARGIN = 0.07
MIN_PRICE, MAX_PRICE = 0.05, 0.95
MIN_HOURS = 1.0  # the last hour is left to the fastest bots
REALIZED_DAYS = 7
SPOT = "https://api.exchange.coinbase.com/products/{}-USD"
DERIBIT = "https://www.deribit.com/api/v2/public/get_volatility_index_data"

_TITLE = re.compile(r"^(Bitcoin|Ethereum|Solana|XRP) (above ___|price) on ([A-Za-z]+ \d{1,2})\??$")
_TOUCH = re.compile(r"^What price will (Bitcoin|Ethereum|Solana|XRP) hit on ([A-Za-z]+ \d{1,2})\??$")


def parse_title(title: str | None):
    """'Bitcoin above ___ on December 4?' -> ('BTC', 'above'); None for anything else."""
    m = _TITLE.match((title or "").strip())
    if not m:
        return None
    return COINS[m.group(1)], "above" if m.group(2).startswith("above") else "range"


def ladder_day(title: str | None):
    """('BTC', 'December 4') for either daily ladder of that coin and day, so the two can be paired; else None."""
    m = _TITLE.match((title or "").strip())
    return (COINS[m.group(1)], m.group(3)) if m else None


def parse_touch(title: str | None):
    """'What price will Bitcoin hit on December 1?' -> 'BTC'; None for anything else (weekly and monthly ones too)."""
    m = _TOUCH.match((title or "").strip())
    return COINS[m.group(1)] if m else None


def touch_level(label: str | None):
    """'↑ 68,000' -> (68000.0, True); '↓ 60,000' -> (60000.0, False); None if it does not parse."""
    g = (label or "").strip()
    up = g.startswith("↑")
    if not (up or g.startswith("↓")):
        return None
    try:
        return _num(g[1:]), up
    except ValueError:
        return None


def _num(s: str) -> float:
    return float(s.replace(",", "").replace("$", "").strip())


def bounds(label: str | None, kind: str):
    """(low, high) the coin's price must end between for Yes; None if the label does not parse."""
    g = (label or "").strip()
    try:
        if kind == "above":
            return _num(g), math.inf
        if g.startswith("<"):
            return 0.0, _num(g[1:])
        if g.startswith(">"):
            return _num(g[1:]), math.inf
        a, b = g.split("-")
        return _num(a), _num(b)
    except ValueError:
        return None


def _phi(x: float) -> float:
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def p_above(spot: float, strike: float, vol: float, years: float) -> float:
    if strike <= 0:
        return 1.0
    if years <= 0 or vol <= 0:
        return 1.0 if spot > strike else 0.0
    s = vol * math.sqrt(years)
    return _phi((math.log(spot / strike) - s * s / 2) / s)


def chance(lo: float, hi: float, spot: float, vol: float, years: float) -> float:
    """Model chance the price ends above lo and below hi."""
    top = 0.0 if hi == math.inf else p_above(spot, hi, vol, years)
    return max(0.0, min(1.0, p_above(spot, lo, vol, years) - top))


def p_touch(spot: float, level: float, vol: float, years: float) -> float:
    """Chance the price touches `level` before the end (no drift; the reflection rule: twice the chance of ending past it)."""
    if years <= 0 or vol <= 0:
        return 0.0
    z = abs(math.log(level / spot)) / (vol * math.sqrt(years))
    return min(1.0, 2 * (1 - _phi(z)))


def range_so_far(coin: str, start: float, now: float, fetch=pmapi.http_json) -> tuple[float, float] | None:
    """(lowest, highest) Coinbase price since `start`, from 5-minute candles (at most a day of them)."""
    a = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(max(start, now - 86400)))
    b = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))
    rows = fetch(SPOT.format(coin) + f"/candles?granularity=300&start={a}&end={b}", None)
    try:
        lows = [float(r[1]) for r in rows]
        highs = [float(r[2]) for r in rows]
    except (TypeError, IndexError, ValueError):
        return None
    return (min(lows), max(highs)) if lows else None


def market_data(coins, now: float, fetch=pmapi.http_json) -> dict[str, tuple[float, float]]:
    """{coin: (price now, yearly volatility)} for the coins asked; a coin whose data cannot be read is left out."""
    out = {}
    for c in sorted(set(coins)):
        try:
            spot = float(fetch(SPOT.format(c) + "/ticker", None)["price"])
            if c in DVOL:
                end = int(now * 1000)
                body = fetch(f"{DERIBIT}?currency={c}&start_timestamp={end - 3 * 3600_000}&end_timestamp={end}"
                             "&resolution=3600", None)
                vol = float(body["result"]["data"][-1][4]) / 100
            else:
                start = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now - REALIZED_DAYS * 86400))
                end = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now))
                rows = fetch(SPOT.format(c) + f"/candles?granularity=3600&start={start}&end={end}", None)
                closes = [float(r[4]) for r in sorted(rows)]
                rets = [math.log(b / a) for a, b in zip(closes, closes[1:]) if a > 0 and b > 0]
                if len(rets) < 100:
                    continue
                vol = math.sqrt(sum(r * r for r in rets) / len(rets) * 24 * 365)
        except (pmapi.ApiError, KeyError, IndexError, TypeError, ValueError):
            continue
        if spot > 0 and 0.05 < vol < 5:
            out[c] = (spot, vol)
    return out


def picks(views: list[dict], sides, now: float, fetch=pmapi.http_json, problems: list | None = None) -> list:
    """[(view, outcome index, price cap, note)], at most one market an event. `sides` is strategies._sides."""
    ladders: dict[str, list] = {}
    for v in views:
        info = parse_title(v.get("event_title"))
        if info and v["hours_left"] > MIN_HOURS:
            ladders.setdefault(v["event_id"], []).append((v, info))
    if not ladders:
        return []
    data = market_data({info[0] for ms in ladders.values() for _, info in ms}, now, fetch)
    missing = sorted({info[0] for ms in ladders.values() for _, info in ms} - set(data))
    if missing and problems is not None:
        problems.append(f"crypto_model: no price or volatility for {', '.join(missing)}")
    out = []
    for ms in ladders.values():
        best = None
        for v, (coin, kind) in ms:
            if coin not in data:
                continue
            b = bounds(v.get("groupItemTitle"), kind)
            if b is None:
                continue
            spot, vol = data[coin]
            p0 = chance(b[0], b[1], spot, vol, v["hours_left"] / 8760)
            for i, ask in sides(v):
                p = p0 if i == 0 else 1 - p0
                edge = p - ask
                if MIN_PRICE <= ask <= MAX_PRICE and edge >= MARGIN - 1e-9 and (best is None or edge > best[3]):
                    note = {"model_chance": round(p, 4), "spot": spot, "vol": round(vol, 4), "edge": round(edge, 4)}
                    best = (v, i, round(min(MAX_PRICE, p - MARGIN), 4), edge, note)
        if best:
            out.append((best[0], best[1], best[2], best[4]))
    return out


# crypto_touch, added 2026-12-02 (second batch): the daily "What price will
# Bitcoin hit on December 1?" markets ("↑ 68,000" reach, "↓ 60,000" dip).
# Each asks whether the price touches a level during that New York day
# (05:00 to 05:00 UTC). The options formula for touching a level: twice the
# chance of ending past it, from today's price and volatility. Our check on
# 212 past days (10 Oct - 1 Dec 2026, half-hourly midpoints, coherent hours
# only, levels already touched left out): buying where the formula beat the
# price by 7c or more paid about +15% to +30% per $1, less later in the day
# (about +5% after 12 hours). Midpoints, not asking prices: the live record
# decides.
TOUCH_DAY_HOURS = 24


def touch_picks(views: list[dict], sides, now: float, fetch=pmapi.http_json, problems: list | None = None) -> list:
    """[(view, outcome index, price cap, note)] for crypto_touch, at most one market an event, only during its day."""
    events: dict[str, list] = {}
    for v in views:
        coin = parse_touch(v.get("event_title"))
        if coin and MIN_HOURS < v["hours_left"] <= TOUCH_DAY_HOURS:
            events.setdefault(v["event_id"], []).append((v, coin))
    if not events:
        return []
    coins = {c for ms in events.values() for _, c in ms}
    data = market_data(coins, now, fetch)
    seen: dict[str, tuple | None] = {}
    out = []
    for ms in events.values():
        best = None
        for v, coin in ms:
            lv = touch_level(v.get("groupItemTitle"))
            if coin not in data or lv is None:
                continue
            start = v["ends_at"] - TOUCH_DAY_HOURS * 3600
            key = f"{coin}-{start}"
            if key not in seen:
                try:
                    seen[key] = range_so_far(coin, start, now, fetch)
                except pmapi.ApiError:
                    seen[key] = None
            lohi = seen[key]
            if lohi is None:
                continue
            level, up = lv
            if (up and lohi[1] >= level) or (not up and lohi[0] <= level):
                continue  # already touched: the market knows, nothing to model
            spot, vol = data[coin]
            if (up and spot >= level) or (not up and spot <= level):
                continue
            p0 = p_touch(spot, level, vol, v["hours_left"] / 8760)
            for i, ask in sides(v):
                p = p0 if i == 0 else 1 - p0
                edge = p - ask
                if MIN_PRICE <= ask <= MAX_PRICE and edge >= MARGIN - 1e-9 and (best is None or edge > best[3]):
                    note = {"model_chance": round(p, 4), "spot": spot, "vol": round(vol, 4), "edge": round(edge, 4)}
                    best = (v, i, round(min(MAX_PRICE, p - MARGIN), 4), edge, note)
        if best:
            out.append((best[0], best[1], best[2], best[4]))
    if problems is not None and coins - set(data):
        problems.append(f"crypto_touch: no price or volatility for {', '.join(sorted(coins - set(data)))}")
    return out
