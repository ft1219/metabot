"""The rules added on 2026-12-02 (nothing_happens, sports_favourite, kalshi_check) and the stopped ten."""
import random

import pytest

import kalshi
import lab
import report
import strategies as S
from tests.test_lab import NOW, gamma

RNG = random.Random(0)
STOPPED = ("sure_thing", "safe_no_week", "sports_underdog", "follow_move", "follow_move_2", "follow_move_crypto",
           "follow_move_cheap", "follow_move_big", "fade_move", "weather_forecast")


def view(**kw):
    tags = kw.pop("tags", [])
    slug = kw.pop("slug", "e")
    m = gamma(**kw)
    m["events"] = [{"id": "ev", "title": kw.get("question", "E"), "slug": slug, "tags": tags}]
    return lab.market_view(m, NOW)


def test_the_ten_failed_rules_are_stopped_and_the_new_ones_run():
    for name in STOPPED:
        assert not S.STRATEGIES[name]["active"] and S.STRATEGIES[name]["retired"] == "2026-12-02"
    for name in ("nothing_happens", "sports_favourite", "kalshi_check"):
        cfg = S.STRATEGIES[name]
        assert cfg["since"] == "2026-12-02" and cfg.get("judge", "bet") == "bet"
    # Judged FAIL on 16 Dec and stopped then; nothing_happens_week and kalshi_check run on.
    for name in ("nothing_happens", "sports_favourite", "crypto_model", "crypto_touch"):
        assert not S.STRATEGIES[name]["active"] and S.STRATEGIES[name]["retired"] == "2026-12-16"
    assert S.STRATEGIES["nothing_happens_week"]["active"]
    for name in ("move_ai", "move_ai_clean", "price_gap", "coin_flip"):
        assert S.STRATEGIES[name]["active"]


def test_stopped_rules_buy_nothing():
    v = view(end_h=5, bid=0.94, ask=0.95)
    assert S.sure_thing(v, RNG) is not None  # the rule itself still works ...
    picks = lab.pick_entries([v], {"traded_events": {}}, RNG)
    assert "sure_thing" not in picks  # ... but the lab no longer asks it


def test_nothing_happens_buys_no_two_days_out():
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22), RNG) == (1, 0.90)
    assert S.nothing_happens(view(end_h=12, bid=0.20, ask=0.22), RNG) is None  # too close to the end
    assert S.nothing_happens(view(end_h=100, bid=0.20, ask=0.22), RNG) is None  # too far
    assert S.nothing_happens(view(end_h=48, bid=0.05, ask=0.06), RNG) is None  # No at 95c: past the band
    assert S.nothing_happens(view(end_h=48, bid=0.45, ask=0.47), RNG) is None  # No at 55c: below the band
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, negRisk=True), RNG) is None  # one of many choices
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, tags=["politics", "sports"]), RNG) is None
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, tags=["hit-price"]), RNG) is None
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, question="Will Bitcoin reach $70k?"), RNG) is None
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, outcomes='["Up", "Down"]'), RNG) is None
    assert S.nothing_happens(view(end_h=48, bid=0.20, ask=0.22, tags=["politics", "mention-markets"]), RNG) == (1, 0.90)


def _game(h_to_start, bid, ask, outcomes='["Knicks", "Bulls"]', slug="nba-nyk-chi-2026-12-01"):
    start = lab.dt.datetime.fromtimestamp(NOW + h_to_start * 3600, lab.dt.timezone.utc).isoformat()
    return view(end_h=h_to_start + 3, bid=bid, ask=ask, outcomes=outcomes, sportsMarketType="moneyline",
                gameStartTime=start, slug=slug)


def test_sports_favourite_is_the_other_side_of_the_underdog():
    v = _game(2, 0.25, 0.27)  # Knicks 25-27c, so the Bulls cost 75c
    assert S.sports_favourite(v, RNG) == (1, 0.88)
    assert S.sports_underdog(v, RNG) == (0, 0.35)
    assert S.sports_favourite(_game(2, 0.70, 0.72), RNG) == (0, 0.88)
    assert S.sports_favourite(_game(5, 0.25, 0.27), RNG) is None  # too early
    assert S.sports_favourite(_game(-0.5, 0.25, 0.27), RNG) is None  # already playing
    assert S.sports_favourite(_game(2, 0.05, 0.07), RNG) is None  # 93c: too dear
    assert S.sports_favourite(_game(2, 0.25, 0.27, outcomes='["Yes", "No"]'), RNG) is None


def test_kalshi_slug_matches_polymarket_game_slugs():
    assert kalshi.slug_of("nba", "KXNBAGAME-26DEC01NYKCHI", ["CHI", "NYK"]) == "nba-nyk-chi-2026-12-01"
    assert kalshi.slug_of("cbb", "KXNCAAMBGAME-26DEC02WAKELSU", ["WAKE", "LSU"]) == "cbb-wake-lsu-2026-12-02"
    assert kalshi.slug_of("nba", "KXNBAGAME-26DEC01NYKCHI", ["NYK", "BOS"]) is None
    assert kalshi.slug_of("nba", "garbage", ["A", "B"]) is None


def _kalshi_fetch(nyk=(0.30, 0.31), chi=(0.69, 0.70)):
    def fetch(url, body):
        assert url.startswith(kalshi.API)
        if "KXNBAGAME" not in url:
            return {"events": [], "cursor": ""}
        return {"cursor": "", "events": [{"event_ticker": "KXNBAGAME-26DEC01NYKCHI", "markets": [
            {"ticker": "KXNBAGAME-26DEC01NYKCHI-NYK", "yes_bid_dollars": str(nyk[0]), "yes_ask_dollars": str(nyk[1])},
            {"ticker": "KXNBAGAME-26DEC01NYKCHI-CHI", "yes_bid_dollars": str(chi[0]), "yes_ask_dollars": str(chi[1])},
        ]}]}
    return fetch


def test_kalshi_check_buys_the_team_polymarket_sells_cheaper():
    v = _game(5, 0.25, 0.26)  # Knicks 26c on Polymarket, 30.5c on Kalshi
    picks, matched = kalshi.picks([v], S._sides, _kalshi_fetch())
    assert matched == 1
    assert len(picks) == 1
    pv, idx, cap, note = picks[0]
    assert idx == 0 and cap == pytest.approx(0.275) and note["team"] == "NYK"
    # 2c apart is not enough
    assert kalshi.picks([_game(5, 0.28, 0.29)], S._sides, _kalshi_fetch())[0] == []
    # a wide Kalshi quote is no reference
    assert kalshi.picks([v], S._sides, _kalshi_fetch(nyk=(0.25, 0.36)))[0] == []
    # never during the game, nor a day ahead
    assert kalshi.picks([_game(0.1, 0.25, 0.26)], S._sides, _kalshi_fetch())[0] == []
    assert kalshi.picks([_game(30, 0.25, 0.26)], S._sides, _kalshi_fetch())[0] == []
    # a game Kalshi does not list
    assert kalshi.picks([_game(5, 0.25, 0.26, slug="nba-bos-lal-2026-12-01")], S._sides, _kalshi_fetch()) == ([], 0)


def test_kalshi_failure_is_a_problem_not_a_crash(tmp_path, monkeypatch):
    monkeypatch.setitem(S.STRATEGIES["kalshi_check"], "active", True)

    def fetch(url, body):
        if url.startswith(kalshi.API):
            raise lab.pmapi.ApiError("kalshi down")
        if "/events?" in url:
            return []
        raise AssertionError(url)

    row = lab.run(tmp_path, NOW, fetch, seed=1)
    assert any("kalshi" in p for p in row["problems"])


def test_report_keeps_stopped_strategies_apart(tmp_path):
    settled = [{"strategy": "sure_thing", "cost": 4.75, "pnl": 0.25, "payout_if_won": 5.0, "won": True,
                "settled_at": int(NOW), "opened_at": int(NOW) - 3600, "legs": [{"outcome": "Yes"}], "title": "Q"}]
    (tmp_path / "settled").mkdir()
    (tmp_path / "settled" / "2026-10.jsonl").write_text("\n".join(lab.json.dumps(r) for r in settled) + "\n")
    text, summary = report.build(tmp_path, NOW, {"positions": [], "verdicts": {"sure_thing": {"verdict": "FAIL"}}})
    top, stopped = text.split("## Stopped strategies (results kept)")
    assert "| sure_thing |" in stopped and "| sure_thing |" not in top
    assert "| nothing_happens_week |" in top
    assert summary["strategies"]["sure_thing"]["verdict"] == "FAIL" and not summary["strategies"]["sure_thing"]["active"]


def test_crypto_titles_and_labels_parse():
    import crypto
    assert crypto.parse_title("Bitcoin above ___ on December 4?") == ("BTC", "above")
    assert crypto.parse_title("XRP price on December 4?") == ("XRP", "range")
    assert crypto.parse_title("What price will Bitcoin hit on December 1?") is None
    assert crypto.bounds("82,000", "above") == (82000.0, float("inf"))
    assert crypto.bounds("<52,000", "range") == (0.0, 52000.0)
    assert crypto.bounds(">70,000", "range") == (70000.0, float("inf"))
    assert crypto.bounds("1.40-1.50", "range") == (1.4, 1.5)
    assert crypto.bounds("junk", "range") is None


def test_crypto_model_chances_add_up():
    import crypto
    spot, vol, years = 60000.0, 0.5, 38 / 8760
    edges = [0, 56000, 58000, 60000, 62000, 64000, float("inf")]
    total = sum(crypto.chance(a, b, spot, vol, years) for a, b in zip(edges, edges[1:]))
    assert total == pytest.approx(1.0)
    assert crypto.chance(60000, float("inf"), spot, vol, years) == pytest.approx(0.4934, abs=0.002)
    assert crypto.chance(70000, float("inf"), spot, vol, 0) == 0.0


def _crypto_fetch(spot=60000.0, dvol=50.0):
    def fetch(url, body):
        if url.endswith("/ticker"):
            return {"price": str(spot)}
        if "get_volatility_index_data" in url:
            return {"result": {"data": [[0, dvol, dvol, dvol, dvol]]}}
        raise AssertionError(url)
    return fetch


def _ladder(label, bid, ask, end_h=38, title="Bitcoin above ___ on December 3?"):
    v = view(end_h=end_h, bid=bid, ask=ask, groupItemTitle=label)
    v["event_title"], v["event_id"] = title, "ladder"
    return v


def test_crypto_model_buys_the_side_the_formula_prefers():
    import crypto
    # model ~0.49 for 60k; market sells Yes at 0.40 -> buy Yes, cap 0.49 - 0.07
    picks = crypto.picks([_ladder("60,000", 0.39, 0.40)], S._sides, NOW, _crypto_fetch())
    assert len(picks) == 1 and picks[0][1] == 0
    assert picks[0][2] == pytest.approx(picks[0][3]["model_chance"] - 0.07, abs=1e-4)
    # market sells No at 0.40 (Yes bid 0.60) -> buy No
    picks = crypto.picks([_ladder("60,000", 0.60, 0.61)], S._sides, NOW, _crypto_fetch())
    assert len(picks) == 1 and picks[0][1] == 1
    # close to the model: nothing
    assert crypto.picks([_ladder("60,000", 0.46, 0.47)], S._sides, NOW, _crypto_fetch()) == []
    # in the last hour: nothing
    assert crypto.picks([_ladder("60,000", 0.39, 0.40, end_h=0.5)], S._sides, NOW, _crypto_fetch()) == []
    # one market an event: the biggest gap
    two = [_ladder("60,000", 0.39, 0.40), _ladder("58,000", 0.50, 0.51)]
    picks = crypto.picks(two, S._sides, NOW, _crypto_fetch())
    assert len(picks) == 1 and picks[0][0]["groupItemTitle"] == "58,000"


def test_crypto_model_without_data_reports_a_problem():
    import crypto

    def fetch(url, body):
        raise lab.pmapi.ApiError("down")
    problems = []
    assert crypto.picks([_ladder("60,000", 0.39, 0.40)], S._sides, NOW, fetch, problems) == []
    assert problems and "BTC" in problems[0]


# ---- second batch (2026-12-02): nothing_happens_week, crypto_touch, ladder_gap

def test_nothing_happens_week_is_the_same_rule_further_out():
    assert S.nothing_happens_week(view(end_h=100, bid=0.20, ask=0.22), RNG) == (1, 0.90)
    assert S.nothing_happens_week(view(end_h=48, bid=0.20, ask=0.22), RNG) is None  # nothing_happens' window
    assert S.nothing_happens_week(view(end_h=200, bid=0.20, ask=0.22), RNG) is None
    assert S.nothing_happens_week(view(end_h=100, bid=0.20, ask=0.22, tags=["sports"]), RNG) is None
    for name in ("nothing_happens_week", "crypto_touch", "ladder_gap"):
        assert S.STRATEGIES[name]["since"] == "2026-12-02"
    assert S.STRATEGIES["ladder_gap"]["judge"] == "arbitrage"


def test_touch_titles_levels_and_chance():
    import crypto
    assert crypto.parse_touch("What price will Bitcoin hit on December 1?") == "BTC"
    assert crypto.parse_touch("What price will Bitcoin hit in December?") is None
    assert crypto.touch_level("↑ 68,000") == (68000.0, True)
    assert crypto.touch_level("↓ 0.90") == (0.9, False)
    assert crypto.touch_level("68,000") is None
    near = crypto.p_touch(60000, 60300, 0.5, 6 / 8760)
    far = crypto.p_touch(60000, 66000, 0.5, 6 / 8760)
    assert 0.5 < near <= 1 and far < 0.01
    # touching is about twice as likely as ending past the level
    assert crypto.p_touch(60000, 62000, 0.5, 1 / 365) == pytest.approx(
        2 * crypto.chance(62000, float("inf"), 60000, 0.5, 1 / 365), abs=0.02)


def _touch(label, bid, ask, end_h=12):
    v = view(end_h=end_h, bid=bid, ask=ask, groupItemTitle=label)
    v["event_title"], v["event_id"] = "What price will Bitcoin hit on December 1?", "touch"
    return v


def _touch_fetch(lo=59000.0, hi=61000.0):
    base = _crypto_fetch()

    def fetch(url, body):
        if "/candles" in url:
            return [[0, lo, hi, 60000, 60000, 1]]
        return base(url, body)
    return fetch


def test_crypto_touch_buys_against_a_far_level_priced_too_high():
    import crypto
    # 66,000 in 12 hours at 50% volatility is far: the formula gives it well under 5%, the market 20c
    picks = crypto.touch_picks([_touch("↑ 66,000", 0.19, 0.20)], S._sides, NOW, _touch_fetch())
    assert len(picks) == 1 and picks[0][1] == 1  # buys No
    # a level already touched today is left alone
    assert crypto.touch_picks([_touch("↑ 61,000", 0.19, 0.20)], S._sides, NOW, _touch_fetch(hi=61500)) == []
    # outside the day (more than 24 hours left) nothing is bought
    assert crypto.touch_picks([_touch("↑ 66,000", 0.19, 0.20, end_h=30)], S._sides, NOW, _touch_fetch()) == []


def _ladder_views(above_bid, range_asks):
    above = view(end_h=30, bid=above_bid, ask=above_bid + 0.01, groupItemTitle="60,000", cid="0xa")
    above["event_title"], above["event_id"] = "Bitcoin above ___ on December 3?", "ev-above"
    out = [above]
    for (label, ask), cid in zip(range_asks, ("0xr1", "0xr2", "0xr3")):
        r = view(end_h=30, bid=ask - 0.01, ask=ask, groupItemTitle=label, cid=cid)
        r["event_title"], r["event_id"] = "Bitcoin price on December 3?", "ev-range"
        out.append(r)
    return out


def _books_fetch(prices):
    def fetch(url, body):
        assert url.endswith("/books")
        return [{"asset_id": b["token_id"], "asks": [{"price": str(prices[b["token_id"]]), "size": "100"}]}
                for b in body]
    return fetch


def test_ladder_gap_buys_a_locked_set_only_when_it_costs_under_a_dollar():
    rngs = [("<60,000", 0.50), ("60,000-62,000", 0.30), (">62,000", 0.15)]
    views = _ladder_views(0.55, rngs)  # No above 60k at 0.45, ranges from 60k up 0.30 + 0.15: 0.90 a set
    prices = {"0xa-no": 0.45, "0xr2-yes": 0.30, "0xr3-yes": 0.15, "0xa-yes": 0.56, "0xr1-yes": 0.50}
    trades = lab.ladder_gap_trades(views, {"traded_events": {}}, NOW, _books_fetch(prices))
    assert len(trades) == 1
    t = trades[0]
    assert [leg["outcome_index"] for leg in t["legs"]] == [1, 0, 0]
    assert t["payout_if_won"] - t["cost"] > 0 and t["cost"] <= lab.GAP_BUDGET_USD
    # the same set at $1.02 is no trade
    views = _ladder_views(0.43, rngs)
    prices["0xa-no"] = 0.57
    assert lab.ladder_gap_trades(views, {"traded_events": {}}, NOW, _books_fetch(prices)) == []
