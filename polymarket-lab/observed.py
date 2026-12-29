"""
temp_observed strategies (round 5, 2026-12-30): daily temperature markets,
bought on what the airport's own weather reports have ALREADY shown that
day, not on a forecast.

A "Lowest temperature in <city> on <date>?" market resolves on the lowest
reading in the routine METAR reports of one airport, over that date in the
station's local time (rounded to a whole degree, half up; Fahrenheit
markets convert first). By late evening, or in the hour or two around
dawn, the lowest reading so far is often the day's lowest. Past check
(real taker trades, 1,500 events, 8 Nov - 28 Dec 2026, built on November,
checked on December): Yes on the range holding the lowest reading so far
won about 5-12c a share more often than its price, in November and in
December alike, at local 04:00-06:59 and 20:00-23:59; not at other hours.
That check can only use prices someone actually traded at, which flatters
it (it did for low_temp_favourite), so the live record at real asking
prices is what counts.

METARs come from aviationweather.gov's public API (no key; the same source
the markets resolve on). The lab runs every 40 minutes, so a report is at
most about an hour old when it is used.
"""
from __future__ import annotations

import datetime as dt
import math
import re
from zoneinfo import ZoneInfo

import pmapi

# ICAO -> IANA time zone, for every station the temperature markets used in Nov-Dec 2026.
# A station not listed is skipped (and reported once a run, so it can be added).
STATIONS = {
    "CYYZ": "America/Toronto", "EDDM": "Europe/Berlin", "EFHK": "Europe/Helsinki", "EGLC": "Europe/London",
    "EHAM": "Europe/Amsterdam", "EPWA": "Europe/Warsaw", "FACT": "Africa/Johannesburg", "KATL": "America/New_York",
    "KAUS": "America/Chicago", "KDAL": "America/Chicago", "KDEN": "America/Denver", "KHOU": "America/Chicago",
    "KLAX": "America/Los_Angeles", "KLGA": "America/New_York", "KMIA": "America/New_York", "KORD": "America/Chicago",
    "KSEA": "America/Los_Angeles", "KSFO": "America/Los_Angeles", "LEMD": "Europe/Madrid", "LFPB": "Europe/Paris",
    "LIMC": "Europe/Rome", "LLBG": "Asia/Jerusalem", "LTAC": "Europe/Istanbul", "LTFM": "Europe/Istanbul",
    "MMMX": "America/Mexico_City", "NZWN": "Pacific/Auckland", "OEJN": "Asia/Riyadh", "OPKC": "Asia/Karachi",
    "RCSS": "Asia/Taipei", "RJTT": "Asia/Tokyo", "RKPK": "Asia/Seoul", "RKSI": "Asia/Seoul",
    "SAEZ": "America/Argentina/Buenos_Aires", "SBGR": "America/Sao_Paulo", "UUWW": "Europe/Moscow",
    "VILK": "Asia/Kolkata", "ZBAA": "Asia/Shanghai", "ZGGG": "Asia/Shanghai", "ZGSZ": "Asia/Shanghai",
    "ZHHH": "Asia/Shanghai", "ZSPD": "Asia/Shanghai", "ZSQD": "Asia/Shanghai", "ZUCK": "Asia/Shanghai",
    "ZUUU": "Asia/Shanghai", "VHHH": "Asia/Hong_Kong",
}
METAR_URL = "https://aviationweather.gov/api/data/metar"

LOW_HOURS = ((4, 7), (20, 24))  # local clock hours [a, b) when temp_observed_low may buy
PRICE = (0.40, 0.90)
MAX_SPREAD = 0.10
MIN_REPORTS = 3  # routine reports already in on the local date before anything is bought


def station_of(description: str | None) -> str | None:
    m = re.search(r"\(([A-Z]{4})\)", description or "")
    return m.group(1) if m else None


def round_half_up(x: float) -> int:
    return math.floor(x + 0.5)


def metar_temp(line: str) -> float | None:
    """Temperature (deg C) of one ROUTINE report: the T-group in tenths if present, else the body's whole degrees."""
    s = line.strip()
    if not s or s.startswith("SPECI"):
        return None
    m = re.search(r"\bT([01])(\d{3})[01]\d{3}\b", s)
    if m:
        return (-1 if m.group(1) == "1" else 1) * int(m.group(2)) / 10
    m = re.search(r"\s(M?\d{2})/(M?\d{2})?(?=\s)", " " + s + " ")
    if m:
        t = m.group(1)
        return -int(t[1:]) if t.startswith("M") else int(t)
    return None


def fetch_metars(stations, now: float, fetch=pmapi.http_json) -> dict[str, list[tuple[float, float]]]:
    """{station: [(utc time, deg C)]} of the ROUTINE reports of the last 30 hours (SPECI reports do not count)."""
    out: dict[str, list[tuple[float, float]]] = {}
    ids = sorted(set(stations))
    for i in range(0, len(ids), 20):
        chunk = ids[i:i + 20]
        rows = fetch(f"{METAR_URL}?ids={','.join(chunk)}&format=json&hours=30", None)
        if rows in (None, ""):
            continue
        if not isinstance(rows, list):
            raise pmapi.ApiError("metar: unexpected shape")
        for r in rows:
            if not isinstance(r, dict) or r.get("icaoId") not in chunk:
                continue
            raw = str(r.get("rawOb") or "")
            if str(r.get("metarType") or "").upper() == "SPECI" or raw.startswith("SPECI"):
                continue
            body = raw[6:] if raw.startswith("METAR ") else raw
            v = metar_temp(body)
            try:
                t = float(r.get("obsTime"))
            except (TypeError, ValueError):
                continue
            if v is not None and t <= now:
                out.setdefault(r["icaoId"], []).append((t, v))
    return out


def range_of(question: str | None) -> tuple[int | None, int | None] | None:
    """(low, high) whole degrees, either may be None for an open end; None if the question is not a range."""
    q = question or ""
    m = re.search(r"be (-?\d+)°[CF] or (below|lower)", q)
    if m:
        return None, int(m.group(1))
    m = re.search(r"be (-?\d+)°[CF] or (higher|above)", q)
    if m:
        return int(m.group(1)), None
    m = re.search(r"between (-?\d+)(?:°[CF])?(?: and |-)(-?\d+)°[CF]", q)
    if m:
        return int(m.group(1)), int(m.group(2))
    m = re.search(r"be (-?\d+)°[CF] on", q)
    if m:
        return int(m.group(1)), int(m.group(1))
    return None


def contains(r: tuple[int | None, int | None], x: int) -> bool:
    return (r[0] is None or x >= r[0]) and (r[1] is None or x <= r[1])


def observation_date(end_ts: float) -> dt.date:
    """The markets end at 12:00 UTC ON the observation date."""
    return dt.datetime.fromtimestamp(end_ts, dt.timezone.utc).date()


def low_picks(views: list[dict], metars: dict[str, list[tuple[float, float]]], now: float) -> tuple[list, list[str]]:
    """
    [(view, 0, price cap, note)] for temp_observed_low, and unknown stations.
    One per event: Yes on the range holding the lowest routine reading so far
    on the local date, inside LOW_HOURS, at 40-90c with a spread of 10c or less.
    """
    events: dict[str, list[dict]] = {}
    for v in views:
        if (v.get("event_title") or "").startswith("Lowest temperature in "):
            events.setdefault(v["event_id"], []).append(v)
    out, unknown = [], set()
    for rows in events.values():
        st = station_of(rows[0].get("description"))
        if not st:
            continue
        if st not in STATIONS:
            unknown.add(st)
            continue
        tz = ZoneInfo(STATIONS[st])
        day = observation_date(rows[0]["ends_at"])
        local = dt.datetime.fromtimestamp(now, tz)
        if local.date() != day or not any(a <= local.hour < b for a, b in LOW_HOURS):
            continue
        so_far = [c for t, c in metars.get(st, []) if t <= now and dt.datetime.fromtimestamp(t, tz).date() == day]
        if len(so_far) < MIN_REPORTS:
            continue
        fahrenheit = "°F" in (rows[0].get("question") or "")
        low = min(round_half_up(c * 9 / 5 + 32) if fahrenheit else round_half_up(c) for c in so_far)
        for v in rows:
            r = range_of(v.get("question"))
            if r is None or not contains(r, low):
                continue
            if [str(o).lower() for o in v.get("outcomes") or []] != ["yes", "no"]:
                break
            try:
                bid, ask = float(v.get("bestBid")), float(v.get("bestAsk"))
            except (TypeError, ValueError):
                break
            if 0 < bid <= ask < 1 and ask - bid <= MAX_SPREAD + 1e-9 and PRICE[0] <= ask <= PRICE[1]:
                out.append((v, 0, PRICE[1], {"station": st, "low_so_far": low, "reports": len(so_far),
                                             "local_hour": local.hour}))
            break
    return out, sorted(unknown)
