"""16 Dec 2026: four more rules stopped after failing; low_temp_favourite added."""
import json

import lab
import strategies as S
from tests.test_lab import NOW, gamma, serial

TITLE = "Lowest temperature in Seoul on December 18?"


def rng_view(cid, bid, ask, end_h=30.0, title=TITLE, ev="ev-low", **kw):
    m = gamma(cid=cid, end_h=end_h, bid=bid, ask=ask, **kw)
    m["events"] = [{"id": ev, "title": title, "slug": "s", "tags": []}]
    return lab.market_view(m, NOW)


def test_failed_rules_of_16_dec_are_stopped_and_the_new_rule_runs():
    for name in ("nothing_happens", "sports_favourite", "crypto_model", "crypto_touch"):
        assert not S.STRATEGIES[name]["active"] and S.STRATEGIES[name]["retired"] == "2026-12-16"
    cfg = S.STRATEGIES["low_temp_favourite"]
    assert cfg["active"] and cfg["since"] == "2026-12-16" and cfg.get("judge", "bet") == "bet"
    for name in ("move_ai", "move_ai_clean", "nothing_happens_week", "price_gap", "ladder_gap", "kalshi_check"):
        assert "retired" not in S.STRATEGIES[name]


def test_low_temp_buys_yes_on_the_favourite_range_only():
    views = [rng_view("0xa", 0.20, 0.22), rng_view("0xb", 0.55, 0.58), rng_view("0xc", 0.10, 0.12)]
    picks = S.low_temp_favourite_picks(views)
    assert [(v["conditionId"], i, cap) for v, i, cap, _ in picks] == [("0xb", 0, 0.90)]


def test_low_temp_skips_wrong_times_prices_spreads_and_other_events():
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.55, 0.58, end_h=12)]) == []  # local day may have begun
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.55, 0.58, end_h=60)]) == []  # too far out
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.93, 0.95)]) == []  # favourite too dear
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.30, 0.35)]) == []  # no real favourite
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.40, 0.58)]) == []  # dead book
    high = "Highest temperature in Seoul on December 18?"
    assert S.low_temp_favourite_picks([rng_view("0xb", 0.55, 0.58, title=high)]) == []


def test_low_temp_trades_in_a_full_run(tmp_path, monkeypatch):
    serial(monkeypatch)
    m = gamma(cid="0xlow", end_h=30, bid=0.55, ask=0.58)
    m["events"] = [{"id": "ev-low", "title": TITLE}]

    def fetch(url, body):
        if "/markets?" in url and "closed=true" in url:
            return []
        if "/events?" in url:
            return [{"id": "ev-low", "title": TITLE, "markets": [m]}] if "offset=0" in url else []
        if url.endswith("/books"):
            return [{"asset_id": b["token_id"], "asks": [{"price": "0.58", "size": "50"}]} for b in body]
        raise AssertionError(url)

    lab.run(tmp_path, NOW, fetch, seed=1)
    rows = [json.loads(line) for f in (tmp_path / "trades").glob("*.jsonl") for line in f.read_text().splitlines()]
    low = [r for r in rows if r["strategy"] == "low_temp_favourite"]
    assert len(low) == 1 and low[0]["legs"][0]["outcome_index"] == 0
    lab.run(tmp_path, NOW + 2400, fetch, seed=2)  # the same event is not bought twice
    rows = [json.loads(line) for f in (tmp_path / "trades").glob("*.jsonl") for line in f.read_text().splitlines()]
    assert len([r for r in rows if r["strategy"] == "low_temp_favourite"]) == 1
