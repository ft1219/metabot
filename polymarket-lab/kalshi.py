"""
kalshi_check: Kalshi as a second opinion on sports games.

Kalshi is a regulated US prediction market with its own, busier order books
for the same NBA, NFL, NHL and college games Polymarket lists. Its market
data is public (no account, no key). Before a game, when Polymarket sells a
team for at least MARGIN less than the middle of Kalshi's quote for that
team, the cheaper venue is probably the one that is wrong, so the lab buys
that team on Polymarket (pretend money, at Polymarket's real asking price).

Matching is exact, not by name: Polymarket's game slugs ("nba-nyk-chi-2026-12-01")
and Kalshi's event tickers ("KXNBAGAME-26DEC01NYKCHI", markets "...-NYK" and
"...-CHI") use the same team codes and date, and Polymarket lists the
outcomes in slug order. A game that does not match both ways is skipped.

Research behind it: the same event can trade at different prices on the two
venues (on 17 Oct 2024 the US election was about 62% on Polymarket and 57%
on Kalshi), and traders who compare venues say the gaps recur where one
venue is thin. Only
Kalshi's middle price with a tight quote (KALSHI_MAX_SPREAD) is used, so one
stale order there cannot make a "gap". This cannot hedge on Kalshi (no
account); it only asks whether Polymarket's cheaper price tends to be wrong.
"""
from __future__ import annotations

import urllib.parse

import pmapi

API = "https://api.elections.kalshi.com/trade-api/v2"
SERIES = {"nba": "KXNBAGAME", "nfl": "KXNFLGAME", "nhl": "KXNHLGAME", "cbb": "KXNCAAMBGAME", "cfb": "KXNCAAFGAME"}
MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
MARGIN = 0.03  # Polymarket's ask must be at least this far under Kalshi's middle price
KALSHI_MAX_SPREAD = 0.03
MIN_HOURS, MAX_HOURS = 0.25, 24.0  # before the game starts; never during it
MAX_PAGES = 5  # per series, 200 events a page


def _f(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if 0 <= v <= 1 else None


def slug_of(league: str, event_ticker: str, codes: list[str]) -> str | None:
    """'nba', 'KXNBAGAME-26DEC01NYKCHI', ['NYK', 'CHI'] -> 'nba-nyk-chi-2026-12-01' (None if it does not parse)."""
    try:
        tail = event_ticker.split("-", 1)[1]
        yy, mon, dd, teams = tail[:2], tail[2:5], tail[5:7], tail[7:]
        date = f"20{int(yy):02d}-{MONTHS.index(mon) + 1:02d}-{int(dd):02d}"
    except (IndexError, ValueError):
        return None
    if len(codes) != 2:
        return None
    for a, b in ((codes[0], codes[1]), (codes[1], codes[0])):
        if teams == a + b:
            return f"{league}-{a.lower()}-{b.lower()}-{date}"
    return None


def quotes(fetch=pmapi.http_json) -> dict[str, dict[str, tuple[float, float]]]:
    """{polymarket slug: {TEAM CODE: (kalshi yes bid, yes ask)}} for every open game Kalshi lists."""
    out: dict[str, dict] = {}
    for league, series in SERIES.items():
        cursor = ""
        for _ in range(MAX_PAGES):
            q = {"series_ticker": series, "status": "open", "with_nested_markets": "true", "limit": 200}
            if cursor:
                q["cursor"] = cursor
            page = fetch(f"{API}/events?{urllib.parse.urlencode(q)}", None)
            if not isinstance(page, dict) or not isinstance(page.get("events"), list):
                raise pmapi.ApiError("kalshi /events: unexpected shape")
            for ev in page["events"]:
                mk = {}
                for m in ev.get("markets") or []:
                    code = str(m.get("ticker") or "").rsplit("-", 1)[-1]
                    bid, ask = _f(m.get("yes_bid_dollars")), _f(m.get("yes_ask_dollars"))
                    if code and bid is not None and ask is not None:
                        mk[code] = (bid, ask)
                slug = slug_of(league, str(ev.get("event_ticker") or ""), list(mk))
                if slug:
                    out[slug] = mk
            cursor = page.get("cursor") or ""
            if not cursor or not page["events"]:
                break
    return out


def picks(views: list[dict], sides, fetch=pmapi.http_json) -> tuple[list, int]:
    """
    ([(view, outcome index, price cap, note)], games matched). `sides` is
    strategies._sides (Polymarket's usable quote). At most one side a game.
    """
    kq = quotes(fetch)
    out, matched = [], 0
    for v in views:
        if v.get("sport") != "moneyline" or v.get("event_slug") not in kq:
            continue
        h = v.get("hours_to_start")
        if h is None or not (MIN_HOURS < h <= MAX_HOURS):
            continue
        parts = v["event_slug"].split("-")
        codes = [parts[1].upper(), parts[2].upper()] if len(parts) >= 3 else []
        k = kq[v["event_slug"]]
        if len(v.get("outcomes") or []) != 2 or set(codes) != set(k):
            continue
        matched += 1
        pm = dict(sides(v))
        best = None
        for i, code in enumerate(codes):
            kb, ka = k[code]
            if ka - kb > KALSHI_MAX_SPREAD + 1e-9 or ka <= 0:
                continue
            mid = (kb + ka) / 2
            ask = pm.get(i)
            if ask is None:
                continue
            gap = mid - ask
            if gap >= MARGIN - 1e-9 and 0.05 <= ask <= 0.95 and (best is None or gap > best[3]):
                note = {"kalshi_bid": kb, "kalshi_ask": ka, "gap": round(gap, 4), "team": code}
                best = (v, i, round(mid - MARGIN, 4), gap, note)
        if best:
            out.append((best[0], best[1], best[2], best[4]))
    return out, matched
