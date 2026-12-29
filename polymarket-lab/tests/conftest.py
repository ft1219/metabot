import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.append(str(ROOT.parent / "polymarket-shadow"))

import pytest  # noqa: E402


@pytest.fixture(autouse=True)
def _no_kalshi_unless_asked(monkeypatch):
    """The fake APIs in most tests know nothing of Kalshi; kalshi_check's own tests switch it back on."""
    import strategies as S
    monkeypatch.setitem(S.STRATEGIES["kalshi_check"], "active", False)


@pytest.fixture(autouse=True)
def _no_crypto_model_unless_asked(monkeypatch):
    """Likewise for crypto_model, which reads Coinbase and Deribit."""
    import strategies as S
    monkeypatch.setitem(S.STRATEGIES["crypto_model"], "active", False)


@pytest.fixture(autouse=True)
def _no_crypto_touch_or_ladder_unless_asked(monkeypatch):
    """crypto_touch reads Coinbase too; ladder_gap is tested on its own."""
    import strategies as S
    monkeypatch.setitem(S.STRATEGIES["crypto_touch"], "active", False)
    monkeypatch.setitem(S.STRATEGIES["ladder_gap"], "active", False)


@pytest.fixture(autouse=True)
def _restore_strategy_switches():
    """strategies.stop_failed switches strategies off in place: give every test the switches as written."""
    import strategies as S
    saved = {n: (c.get("active"), c.get("retired")) for n, c in S.STRATEGIES.items()}
    yield
    for n, (active, retired) in saved.items():
        S.STRATEGIES[n]["active"] = active
        if retired is None:
            S.STRATEGIES[n].pop("retired", None)
        else:
            S.STRATEGIES[n]["retired"] = retired
