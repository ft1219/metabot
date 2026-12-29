import datetime as dt

import observed as O
import strategies as S


def test_metar_temperature_reading():
    assert O.metar_temp("EDDM 290920Z AUTO 26012KT CAVOK 07/04 Q1023 NOSIG") == 7
    assert O.metar_temp("KLGA 290951Z 31008KT 10SM FEW250 M02/M09 A3030 RMK AO2 SLP262 T10171022") == -1.7
    assert O.metar_temp("EGLC 290950Z AUTO 24008KT 9999 NCD M01/M03 Q1030") == -1
    assert O.metar_temp("SPECI KLGA 291003Z 31008KT 10SM M02/M09 A3030") is None
    assert O.metar_temp("EDDM 290920Z AUTO 26012KT CAVOK ////// Q1023") is None
    assert O.round_half_up(-8.5) == -8 and O.round_half_up(16.5) == 17 and O.round_half_up(17.4) == 17


def test_ranges_from_questions():
    assert O.range_of("Will the lowest temperature in Munich be -11°C or below on November 29?") == (None, -11)
    assert O.range_of("Will the lowest temperature in Munich be -1°C or higher on November 29?") == (-1, None)
    assert O.range_of("Will the lowest temperature in Munich be -5°C on November 29?") == (-5, -5)
    assert O.range_of("Will the lowest temperature in New York City be between 38-39°F on November 30?") == (38, 39)
    assert O.range_of("Will the lowest temperature in New York City be between 40°F and 41°F on December 29?") == (40, 41)
    assert O.range_of("Will it rain?") is None


def _view(q, bid, ask, eid="ev1", end="2026-12-29T12:00:00Z"):
    end_ts = dt.datetime.fromisoformat(end.replace("Z", "+00:00")).timestamp()
    return {"conditionId": q, "question": q, "bestBid": bid, "bestAsk": ask, "outcomes": ["Yes", "No"],
            "event_id": eid, "event_title": "Lowest temperature in New York City on December 29?", "ends_at": end_ts,
            "description": "the lowest temperature reported at LaGuardia Airport (KLGA) on 29 Dec '26"}


def _t(s):
    return dt.datetime.fromisoformat(s).timestamp()


def test_buys_the_range_holding_the_lowest_reading_so_far_at_the_right_hours():
    views = [_view("Will the lowest temperature in New York City be between 38°F and 39°F on December 29?", 0.10, 0.12),
             _view("Will the lowest temperature in New York City be between 40°F and 41°F on December 29?", 0.62, 0.66),
             _view("Will the lowest temperature in New York City be 42°F or higher on December 29?", 0.20, 0.22)]
    # local (New York) 29 Dec: readings at 00:51, 01:51, 02:51 and 03:51 EST; lowest 4.9C = 40.82F -> 41F
    metars = {"KLGA": [(_t("2026-12-29T05:51:00+00:00"), 6.1), (_t("2026-12-29T06:51:00+00:00"), 5.6),
                       (_t("2026-12-29T07:51:00+00:00"), 4.9), (_t("2026-12-29T08:51:00+00:00"), 5.0),
                       (_t("2026-12-29T03:51:00+00:00"), -9.0)]}  # 22:51 on the 28th local: another day, ignored
    at_4am = _t("2026-12-29T09:10:00+00:00")
    picks, unknown = O.low_picks(views, metars, at_4am)
    assert unknown == [] and len(picks) == 1
    v, idx, cap, note = picks[0]
    assert "40°F and 41°F" in v["question"] and idx == 0 and cap == 0.90 and note["low_so_far"] == 41
    assert O.low_picks(views, metars, _t("2026-12-29T15:00:00+00:00"))[0] == []  # 10 am local: not a buying hour
    assert O.low_picks(views, metars, _t("2026-12-30T09:10:00+00:00"))[0] == []  # the next local day
    dear = [dict(v, bestBid=0.91, bestAsk=0.93) if "40°F" in v["question"] else v for v in views]
    assert O.low_picks(dear, metars, at_4am)[0] == []  # above 90c
    few = {"KLGA": metars["KLGA"][:2]}
    assert O.low_picks(views, few, at_4am)[0] == []  # fewer than 3 reports in


def test_unknown_station_is_reported_not_guessed():
    v = dict(_view("Will the lowest temperature in New York City be 41°F on December 29?", 0.6, 0.62),
             description="reported at Nowhere Field (XXXX)")
    assert O.low_picks([v], {}, _t("2026-12-29T09:10:00+00:00")) == ([], ["XXXX"])


def test_fetch_keeps_routine_reports_only():
    rows = [{"icaoId": "KLGA", "obsTime": 100, "metarType": "METAR", "rawOb": "METAR KLGA 290951Z 31008KT M02/M09 A3030 RMK T10171022"},
            {"icaoId": "KLGA", "obsTime": 200, "metarType": "SPECI", "rawOb": "SPECI KLGA 291003Z 31008KT M05/M09 A3030"},
            {"icaoId": "KLGA", "obsTime": 900, "metarType": "METAR", "rawOb": "METAR KLGA 291051Z 31008KT M01/M09 A3030"}]
    got = O.fetch_metars(["KLGA"], 500, lambda url, body: rows)
    assert got == {"KLGA": [(100.0, -1.7)]}  # the special report is not counted; 900 is after "now"


def test_new_rule_is_strict():
    cfg = S.STRATEGIES["temp_observed_low"]
    assert cfg["active"] and cfg["pass_rule"] == S.STRICT and cfg["since"] == "2026-12-30"
