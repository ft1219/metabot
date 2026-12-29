"""
Throwaway: scores every arm and checks PLAN.md's hypotheses, offline.

    cd metaculus-bot && poetry run python ../experiments/analyze.py [--peek]

--peek prints only pipeline facts (counts, failures, cost), no comparisons:
PLAN.md allows results only at the verdict.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import math
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "metaculus-bot"))
sys.path.insert(0, str(HERE))

from forecasting_tools import BinaryQuestion, MultipleChoiceQuestion  # noqa: E402
from forecasting_tools.data_models.numeric_report import NumericReport  # noqa: E402
from forecasting_tools.data_models.numeric_report import NumericDistribution, Percentile  # noqa: E402
from forecasting_tools.data_models.questions import OutOfBoundsResolution  # noqa: E402

import scoring  # noqa: E402
from arena import DATA, live_by_question, load_question, read_jsonl  # noqa: E402

FLOOR, CEIL = 0.01, 0.99


# ------------------------------------------------------------- live preds ----
def _po(**k):
    return ("opt", k["option_name"], k["probability"])


def _pc(**k):
    return [k["percentile"], k["value"]]


def parse_live(q, texts: list[str]):
    out = []
    for t in texts:
        t = t.strip()
        if isinstance(q, BinaryQuestion):
            out.append(float(t))
        elif isinstance(q, MultipleChoiceQuestion):
            body = t.split("=", 1)[1] if t.startswith("predicted_options=") else t
            items = eval(body, {"__builtins__": {}}, {"PredictedOption": _po})  # our own bot's log text
            out.append({name: p for _, name, p in items})
        else:
            out.append(eval(t, {"__builtins__": {}}, {"Percentile": _pc}))
    return out


# -------------------------------------------------------------- aggregate ----
def aggregate(q, preds: list, how: str = "default"):
    if isinstance(q, BinaryQuestion):
        ps = [min(CEIL, max(FLOOR, float(p))) for p in preds]
        return statistics.fmean(ps) if how == "mean" else statistics.median(ps)
    if isinstance(q, MultipleChoiceQuestion):
        out = {}
        for o in q.options:
            vals = []
            for p in preds:
                folded = {k.strip().casefold(): v for k, v in p.items()}
                vals.append(p.get(o, folded.get(o.strip().casefold(), 0.0)))
            out[o] = statistics.fmean(vals)
        s = sum(out.values()) or 1.0
        return {k: v / s for k, v in out.items()}
    dists = [NumericDistribution.from_question([Percentile(percentile=a, value=b) for a, b in p], q) for p in preds]
    return asyncio.run(NumericReport.aggregate_predictions(dists, q))


def score(q, agg) -> float:
    if isinstance(q, BinaryQuestion):
        return scoring.binary(agg, q.typed_resolution)
    if isinstance(q, MultipleChoiceQuestion):
        return scoring.multiple_choice(agg, q.resolution_string)
    res = q.typed_resolution
    cdf = agg.get_cdf()
    resolved = res.value if isinstance(res, OutOfBoundsResolution) else res
    return scoring.numeric([c.value for c in cdf], [c.percentile for c in cdf], resolved,
                           q.open_lower_bound, q.open_upper_bound)


# ----------------------------------------------------------------- stats ----
def t_p(d: list[float]) -> tuple[float, float, float, float]:
    """(mean, low95, high95, two-sided p) of paired differences; normal-t approximation."""
    n = len(d)
    m = statistics.fmean(d)
    if n < 3:
        return m, float("nan"), float("nan"), 1.0
    se = statistics.stdev(d) / math.sqrt(n)
    if se == 0:
        return m, m, m, 0.0 if m else 1.0
    t = m / se
    # Student t tail via the regularized incomplete beta is overkill here; df>=30 makes normal close.
    df = n - 1
    z = t * (1 - 1 / (4 * df)) / math.sqrt(1 + t * t / (2 * df))
    p = math.erfc(abs(z) / math.sqrt(2))
    half = (1.96 + 2.4 / df) * se
    return m, m - half, m + half, p


def holm(ps: dict[str, float]) -> dict[str, float]:
    items = sorted(ps.items(), key=lambda kv: kv[1])
    out, running = {}, 0.0
    k = len(items)
    for i, (name, p) in enumerate(items):
        running = max(running, min(1.0, (k - i) * p))
        out[name] = running
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--peek", action="store_true")
    args = ap.parse_args()
    status = json.loads((DATA / "questions_status.json").read_text())
    live = live_by_question()
    arms = {}
    for path in sorted(DATA.glob("arm_*.jsonl")):
        arms[path.stem[4:]] = {r["post_id"]: r["preds"] for r in read_jsonl(path)}
    qs = {}
    for pid in live:
        if status.get(str(pid), {}).get("status") == "resolved":
            q = load_question(pid)
            if q is not None:
                qs[pid] = q
    from collections import Counter
    print("status:", Counter(v["status"] for v in status.values()))
    print("resolved by tournament/type:", Counter((status[str(p)]["tournament"], status[str(p)]["type"]) for p in qs))
    print("arms:", {a: len(v) for a, v in arms.items()})
    spend = json.loads((DATA / "spend.json").read_text()) if (DATA / "spend.json").exists() else {}
    print("spend:", spend.get("usd"), spend.get("runs", [])[-5:])
    if args.peek:
        return 0

    rows = []
    for pid, q in qs.items():
        tour = status[str(pid)]["tournament"]
        lv = parse_live(q, live[pid]["live"]) if live[pid]["live"] else None
        r = {"pid": pid, "tour": tour, "type": type(q).__name__, "title": q.question_text[:70]}
        fable = lv if tour == "main" else arms.get("fable3", {}).get(pid)
        if fable:
            r["current"] = score(q, aggregate(q, fable))
            if isinstance(q, BinaryQuestion):
                r["H4"] = score(q, aggregate(q, fable, "mean"))
                r["H5"] = score(q, min(0.97, max(0.03, aggregate(q, fable))))
        if tour == "main" and lv and pid in arms.get("fable", {}):
            r["fable_rerun"] = score(q, aggregate(q, arms["fable"][pid]))
        opus = arms.get("opus56", {}).get(pid)
        if opus and fable:
            # Amendment 1: equal prediction counts on each side.
            r["H1"] = score(q, aggregate(q, opus if tour == "main" else opus[:3]))
            if tour == "main" and len(fable) >= 3:
                r["H3"] = score(q, aggregate(q, fable[:3] + opus[:2]))
        if tour == "minibench" and lv and fable:
            r["sol_live"] = score(q, aggregate(q, lv))
            r["H2"] = score(q, aggregate(q, fable[:3] + lv[:2]))
            r["H2_base"] = score(q, aggregate(q, fable[:3]))
        rows.append(r)
    (DATA / "scored.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False))

    print("\nPLAN.md hypotheses (mean paired difference in baseline score per question):")
    ps, lines = {}, {}
    for h in ("H1", "H2", "H3", "H4", "H5"):
        base = "H2_base" if h == "H2" else "current"
        d = [r[h] - r[base] for r in rows if h in r and base in r]
        if len(d) < 3:
            print(f"  {h}: n={len(d)} (not enough)")
            continue
        m, lo, hi, p = t_p(d)
        ps[h] = p
        lines[h] = (len(d), m, lo, hi, p, sum(x > 0 for x in d), sum(x < 0 for x in d))
    adj = holm(ps)
    for h, (n, m, lo, hi, p, w, l) in lines.items():
        verdict = "PASS" if n >= 40 and m > 0 and adj[h] < 0.05 else ("too few" if n < 40 else "no")
        print(f"  {h}: n={n} mean {m:+.2f} (95% {lo:+.2f}..{hi:+.2f}) p={p:.3f} holm={adj[h]:.3f} "
              f"better/worse {w}/{l} -> {verdict}")

    print("\nDescriptive (not part of the decision):")
    for a, b, label in (("fable_rerun", "current", "Fable re-run vs live Fable (main; same setup, shows noise/leak)"),
                        ("sol_live", "current", "live GPT-6 Sol vs Fable re-run (MiniBench)")):
        d = [r[a] - r[b] for r in rows if a in r and b in r]
        if len(d) >= 3:
            m, lo, hi, p = t_p(d)
            print(f"  {label}: n={len(d)} {m:+.2f} ({lo:+.2f}..{hi:+.2f})")
    for t in sorted({r["type"] for r in rows}):
        sub = [r for r in rows if r["type"] == t and "current" in r]
        if sub:
            parts = [f"current {statistics.fmean(r['current'] for r in sub):+.1f}"]
            for h in ("H1", "H3"):
                s2 = [r for r in sub if h in r]
                if s2:
                    parts.append(f"{h} {statistics.fmean(r[h] - r['current'] for r in s2):+.1f} (n={len(s2)})")
            print(f"  {t}: n={len(sub)} " + ", ".join(parts))
    return 0


if __name__ == "__main__":
    sys.exit(main())
