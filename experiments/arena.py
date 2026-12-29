"""
Throwaway next-season test (see experiments/PLAN.md). Runs in GitHub Actions
(Metaculus and the Claude API keys live there); never posts anything.

    python experiments/arena.py lookup                 # cache resolved questions
    python experiments/arena.py run ARM [--scope main|minibench|all] [--limit N] [--max-usd X]

Inputs: experiments/data/live.jsonl (from collect_logs.py).
Outputs: experiments/data/questions/<post>.json (resolved questions' post JSON),
experiments/data/questions_status.json, experiments/data/arm_<ARM>.jsonl,
experiments/data/spend.json. Scoring and comparisons: analyze.py, offline.
"""
from __future__ import annotations

import argparse
import asyncio
import contextvars
import dataclasses
import json
import logging
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT / "metaculus-bot"))
sys.path.insert(0, str(HERE))

import litellm  # noqa: E402
from forecasting_tools import (  # noqa: E402
    BinaryQuestion,
    DateQuestion,
    MetaculusClient,
    MultipleChoiceQuestion,
    NumericQuestion,
)
from forecasting_tools.data_models.questions import CanceledResolution, QuestionState  # noqa: E402

import main as bot  # noqa: E402
from bot_config import forecaster_kwargs, load_settings  # noqa: E402
from budget import RunBudget  # noqa: E402
from claude_api import ClaudeApiLlm, ClaudeApiStatus  # noqa: E402
from openai_credit import parser_status  # noqa: E402

logger = logging.getLogger("arena")
DATA = HERE / "data"
QDIR = DATA / "questions"
TOTAL_LIMIT_USD = 75.0  # PLAN.md: the whole test's Claude credit
QUESTIONS_AT_ONCE = 4

# Prices for models budget.py does not list (Anthropic's list, cached 2026-12-10).
for name, (i, o, cr, cw) in {"claude-opus-5-6": (4.0, 20.0, 0.20, 5.00),
                              "claude-sonnet-5-6": (2.0, 10.0, 0.10, 2.50)}.items():
    entry = {"input_cost_per_token": i / 1e6, "output_cost_per_token": o / 1e6,
             "cache_read_input_token_cost": cr / 1e6, "cache_creation_input_token_cost": cw / 1e6,
             "litellm_provider": "anthropic", "mode": "chat"}
    litellm.register_model({name: entry, f"anthropic/{name}": entry})

# name: (model, effort or None = model default, predictions per question)
ARMS = {
    "fable": ("anthropic/claude-fable-5-2", None, 5),
    "fable3": ("anthropic/claude-fable-5-2", None, 3),
    "opus56": ("anthropic/claude-opus-5-6", "high", 5),
}

# --------------------------------------------------------------- "today" ----
AS_OF: contextvars.ContextVar[datetime | None] = contextvars.ContextVar("as_of", default=None)


class _AsOf(datetime):
    @classmethod
    def now(cls, tz=None):  # type: ignore[override]
        at = AS_OF.get()
        if at is None:
            return datetime.now(tz)
        return at.astimezone(tz) if tz is not None else at.astimezone(timezone.utc).replace(tzinfo=None)


bot.datetime = _AsOf


def when(iso: str) -> datetime:
    return datetime.fromisoformat(iso.split(".")[0].rstrip("Z")).replace(tzinfo=timezone.utc)


# -------------------------------------------------------------- data files ----
def read_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [json.loads(x) for x in path.read_text().splitlines() if x.strip()]


def append_jsonl(path: Path, rows: list[dict]) -> None:
    with path.open("a") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")


def live_by_question() -> dict[int, dict]:
    out: dict[int, dict] = {}
    for r in sorted(read_jsonl(DATA / "live.jsonl"), key=lambda r: r["at"]):
        out[r["post_id"]] = r  # the latest research is what was posted
    return out


SUPPORTED = (BinaryQuestion, MultipleChoiceQuestion, NumericQuestion, DateQuestion)


def load_question(post_id: int):
    path = QDIR / f"{post_id}.json"
    if not path.exists():
        return None
    saved = json.loads(path.read_text())
    cls = {c.__name__: c for c in (*SUPPORTED, *NumericQuestion.__subclasses__())}[saved["class"]]
    return cls.from_metaculus_api_json(saved["api_json"])


def tournament_of(q) -> str:
    slugs = " ".join(q.tournament_slugs or []).lower()
    return "minibench" if "minibench" in slugs else ("main" if slugs else "other")


# ------------------------------------------------------------------ lookup ----
def lookup(args) -> int:
    QDIR.mkdir(parents=True, exist_ok=True)
    status_path = DATA / "questions_status.json"
    status = json.loads(status_path.read_text()) if status_path.exists() else {}
    client = MetaculusClient()
    counts: dict[str, int] = {}
    for pid in sorted(live_by_question()):
        if status.get(str(pid), {}).get("status") in ("resolved", "annulled", "unsupported"):
            counts[status[str(pid)]["status"]] = counts.get(status[str(pid)]["status"], 0) + 1
            continue
        try:
            q = client.get_question_by_post_id(pid)
        except Exception as e:
            logger.warning(f"{pid}: {type(e).__name__}: {str(e)[:150]}")
            st = "error"
            q = None
        else:
            if not isinstance(q, SUPPORTED):
                st = "unsupported"
            elif q.state != QuestionState.RESOLVED:
                st = "open"
            elif q.typed_resolution is None or isinstance(q.typed_resolution, CanceledResolution):
                st = "annulled"
            elif isinstance(q, MultipleChoiceQuestion) and q.resolution_string not in q.options:
                st = "unsupported"
            else:
                st = "resolved"
        entry = {"status": st, "checked": datetime.now(timezone.utc).isoformat(timespec="seconds")}
        if q is not None and isinstance(q, SUPPORTED):
            entry.update({"type": type(q).__name__, "tournament": tournament_of(q),
                          "title": q.question_text,
                          "scheduled": q.scheduled_resolution_time.isoformat() if q.scheduled_resolution_time else None})
        if st == "resolved":
            (QDIR / f"{pid}.json").write_text(json.dumps({"class": type(q).__name__, "api_json": q.api_json},
                                                         ensure_ascii=False))
        status[str(pid)] = entry
        counts[st] = counts.get(st, 0) + 1
        status_path.write_text(json.dumps(status, indent=1, ensure_ascii=False))
    print("Question status:", counts)
    return 0


# ------------------------------------------------------------- forecasting ----
def serialize(q, p):
    if isinstance(q, BinaryQuestion):
        return float(p)
    if isinstance(q, MultipleChoiceQuestion):
        return {o.option_name: o.probability for o in p.predicted_options}
    return [[x.percentile, x.value] for x in p.declared_percentiles]


class Arm:
    def __init__(self, name: str, settings, budget, parser):
        model, effort, n = ARMS[name]
        self.name, self.n = name, n
        settings = dataclasses.replace(settings, predictions_per_question=n)
        self.bot = bot.make_bot(settings, budget, publish=False, forecast_model=model, parser=parser)
        kwargs = forecaster_kwargs(settings, model)
        if effort:
            kwargs["output_config"] = {"effort": effort}
        # No OpenRouter fallback: a forecast the Claude API cannot make fails
        # instead of costing cash.
        self.bot._llms["default"] = ClaudeApiLlm(model=model, budget=budget, timeout=300,
                                                 status=ClaudeApiStatus(), fallback=None, **kwargs)
        self.bot.skip_previously_forecasted_questions = False
        self.bot.required_successful_predictions = 1.0
        self.texts: dict[int, str] = {}
        self.preds: dict[int, list] = {}
        arm = self

        async def fixed_research(question) -> str:
            return arm.texts[question.id_of_post]

        self.bot.run_research = fixed_research
        original = self.bot._aggregate_predictions

        async def keep(predictions, question):
            arm.preds[question.id_of_post] = [serialize(question, p) for p in predictions]
            return await original(predictions, question)

        self.bot._aggregate_predictions = keep

    async def forecast(self, q, live: dict) -> dict:
        AS_OF.set(when(live["at"]))
        self.texts[q.id_of_post] = live["text"]
        (report,) = await self.bot.forecast_questions([q], return_exceptions=True)
        if isinstance(report, BaseException):
            raise report
        return {"post_id": q.id_of_post, "arm": self.name, "preds": self.preds.pop(q.id_of_post),
                "as_of": live["at"], "at": datetime.now(timezone.utc).isoformat(timespec="seconds")}


async def run_arm(args) -> int:
    spend_path = DATA / "spend.json"
    spend = json.loads(spend_path.read_text()) if spend_path.exists() else {"usd": 0.0, "runs": []}
    left = TOTAL_LIMIT_USD - spend["usd"]
    budget = RunBudget(max(0.0, min(args.max_usd, left)), 5000)
    settings = load_settings()
    arm = Arm(args.arm, settings, budget, parser_status())
    out = DATA / f"arm_{args.arm}.jsonl"
    done = {r["post_id"] for r in read_jsonl(out)}
    status = json.loads((DATA / "questions_status.json").read_text())
    live = live_by_question()
    todo = []
    for pid, row in sorted(live.items(), key=lambda kv: kv[1]["at"]):
        st = status.get(str(pid), {})
        if pid in done or st.get("status") != "resolved":
            continue
        if args.scope != "all" and st.get("tournament") != args.scope:
            continue
        q = load_question(pid)
        if q is not None:
            todo.append((q, row))
    if args.limit:
        todo = todo[: args.limit]
    print(f"{args.arm}: {len(todo)} question(s) to forecast; budget ${budget.max_cost_usd:.2f}", flush=True)
    per_q_guess = {"fable": 0.45, "fable3": 0.3, "opus56": 0.25}.get(args.arm, 0.5)
    deadline = time.monotonic() + 60 * args.minutes
    problems, n_done = [], 0
    for i in range(0, len(todo), QUESTIONS_AT_ONCE):
        chunk = todo[i : i + QUESTIONS_AT_ONCE]
        if budget.spent_usd + per_q_guess * len(chunk) > budget.max_cost_usd or time.monotonic() > deadline:
            problems.append(f"stopped with {len(todo) - i} question(s) left (budget or time)")
            break
        results = await asyncio.gather(*(arm.forecast(q, r) for q, r in chunk), return_exceptions=True)
        rows = []
        for (q, r), res in zip(chunk, results):
            if isinstance(res, BaseException):
                problems.append(f"{q.page_url}: {type(res).__name__}: {str(res)[:200]}")
            else:
                rows.append(res)
        append_jsonl(out, rows)
        n_done += len(rows)
        spend["usd"] = round(spend["usd"] + budget.spent_usd - spend.get("_counted", 0.0), 4)
        spend["_counted"] = budget.spent_usd
        spend_path.write_text(json.dumps(spend))
    spend.pop("_counted", None)
    spend["runs"].append({"arm": args.arm, "usd": round(budget.spent_usd, 4), "questions": n_done,
                          "at": datetime.now(timezone.utc).isoformat(timespec="seconds")})
    spend_path.write_text(json.dumps(spend))
    for p in problems:
        print(f"::warning title=arena::{p}")
    print(f"{args.arm}: {n_done} forecast. {budget.cost_line()} Test total ${spend['usd']:.2f} of ${TOTAL_LIMIT_USD:.0f}.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("lookup")
    r = sub.add_parser("run")
    r.add_argument("arm", choices=sorted(ARMS))
    r.add_argument("--scope", default="all", choices=["all", "main", "minibench"])
    r.add_argument("--limit", type=int, default=0)
    r.add_argument("--max-usd", type=float, default=10.0)
    r.add_argument("--minutes", type=float, default=80)
    args = ap.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    logging.getLogger("LiteLLM").setLevel(logging.WARNING)
    if args.cmd == "lookup":
        return lookup(args)
    return asyncio.run(run_arm(args))


if __name__ == "__main__":
    sys.exit(main())
