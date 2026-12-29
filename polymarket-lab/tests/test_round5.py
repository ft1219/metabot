import report
import strategies as S

from .test_lab import NOW


def test_rules_stopped_on_29_dec():
    for name in ("move_ai", "move_ai_clean", "nothing_happens_week"):
        assert not S.STRATEGIES[name]["active"] and S.STRATEGIES[name]["retired"] == "2026-12-29"


def test_a_stored_fail_stops_a_strategy_by_itself():
    assert S.STRATEGIES["low_temp_favourite"]["active"]
    out = S.stop_failed({"low_temp_favourite": {"verdict": "FAIL", "at": int(NOW)},
                         "coin_flip": {"verdict": "PASS", "at": int(NOW)}})
    assert out == ["low_temp_favourite"]
    assert not S.STRATEGIES["low_temp_favourite"]["active"] and S.STRATEGIES["low_temp_favourite"]["retired"]
    assert S.STRATEGIES["coin_flip"]["active"]
    assert S.stop_failed({"low_temp_favourite": {"verdict": "FAIL", "at": int(NOW)}}) == []  # already off


def _settled(n, won_every, price, t0, strategy="new_rule"):
    rows = []
    for i in range(n):
        won = i % won_every == 0
        rows.append({"strategy": strategy, "cost": price * 10, "pnl": (10 - price * 10) if won else -price * 10,
                     "payout_if_won": 10.0, "won": won, "opened_at": t0 + i * 86400 // 3,
                     "settled_at": t0 + i * 86400 // 3 + 3600, "legs": [{"outcome": "Yes"}], "title": "Q"})
    return rows


def test_strict_rule_needs_one_in_a_thousand_then_a_second_fresh_pass(monkeypatch):
    monkeypatch.setitem(S.STRATEGIES, "new_rule", {"rule": None, "active": True, "since": "2026-10-01",
                                                   "pass_rule": S.STRICT, "plain": "test"})
    st = {"settled": 60, "wins": 40, "pnl": 50.0, "p_luck": 0.005, "days": 20}
    assert report.judge("new_rule", st, 20) == "FAIL"  # 1 in 200 would pass the old rule, not the strict one
    assert report.judge("sure_thing", st, 20) == "PASS"
    st["p_luck"] = 0.0005
    assert report.judge("new_rule", st, 20) == report.ROUND1
    assert report.judge_round2("new_rule", dict(st, p_luck=0.005), 13) is None  # too early
    assert report.judge_round2("new_rule", dict(st, p_luck=0.005), 15) == "PASS"
    assert report.judge_round2("new_rule", dict(st, p_luck=0.05), 15) == "FAIL"
    assert report.judge_round2("new_rule", dict(st, pnl=-1.0, p_luck=0.005), 15) == "FAIL"


def test_round2_counts_only_trades_opened_after_round1(tmp_path, monkeypatch):
    import json
    monkeypatch.setitem(S.STRATEGIES, "new_rule", {"rule": None, "active": True, "since": "2026-09-01",
                                                   "pass_rule": S.STRICT, "plain": "test"})
    r1_at = int(NOW) - 20 * 86400
    old = _settled(90, 1, 0.5, r1_at - 40 * 86400)  # all wins, but before round 1: must not count
    fresh = _settled(45, 3, 0.5, r1_at + 3600)  # wins 1 in 3 at 50c: loses money
    (tmp_path / "settled").mkdir()
    (tmp_path / "settled" / "2026-10.jsonl").write_text("\n".join(json.dumps(r) for r in old + fresh) + "\n")
    state = {"positions": [], "verdicts": {"new_rule": {"verdict": report.ROUND1, "at": r1_at}}}
    text, summary = report.build(tmp_path, NOW, state)
    v = state["verdicts"]["new_rule"]
    assert v["verdict"] == "FAIL" and v["round1_at"] == r1_at and v["round2"]["settled"] == 45
    assert not S.STRATEGIES["new_rule"]["active"]  # the FAIL stops it at once
    assert "pass twice" in text


def test_a_rule_stopped_before_its_judgment_shows_stopped_early_not_fail():
    st = {"settled": 130, "wins": 31, "pnl": -114.0, "p_luck": 0.9, "days": 38}
    assert report.verdict("move_ai_clean", st, 40) == "stopped early"
