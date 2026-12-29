"""
Throwaway (run locally with the gh CLI): reads the bot's forecast-job logs
since ChatGPT web search went live and saves, per question, the research the
bot had and its own live predictions, to experiments/data/live.jsonl.

    python3 experiments/collect_logs.py [--known-runs FILE]

--known-runs: a news-test research.jsonl; runs up to its newest entry are
read only if they appear in it (only those had a forecast job), so the
thousands of empty runs before then are not listed job by job.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import logs  # noqa: E402

REPO = "ft1219/metabot"
START = "2026-11-17T06:53:00Z"
OUT = HERE / "data" / "live.jsonl"
PRED = re.compile(r" - __main__ - INFO - Forecasted URL (\S+) with prediction: (.*)$")
MODEL_LINE = re.compile(r"\*LLMs\*: `\{'default': \{'original_model': '([^']+)'")
FALLBACK = re.compile(r"The Claude API could not make this forecast")


def gh(path: str):
    out = subprocess.run(["gh", "api", path], capture_output=True, timeout=300)
    if out.returncode:
        raise RuntimeError(f"gh api {path}: {out.stderr.decode()[:200]}")
    return out.stdout


def runs_since(start: str) -> list[dict]:
    """GitHub lists at most 1,000 runs per query, so ask week by week."""
    from datetime import datetime, timedelta, timezone
    at = datetime.fromisoformat(start.rstrip("Z")).replace(tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    runs: dict[int, dict] = {}
    while at < now:
        end = at + timedelta(days=5)
        window = f"{at:%Y-%m-%dT%H:%M:%SZ}..{end:%Y-%m-%dT%H:%M:%SZ}"
        page = 1
        while True:
            batch = json.loads(gh(f"repos/{REPO}/actions/workflows/metaculus-forecast.yaml/runs"
                                  f"?status=completed&created={window}&per_page=100&page={page}"))["workflow_runs"]
            for r in batch:
                runs[r["id"]] = r
            if len(batch) < 100:
                break
            page += 1
        at = end
    return list(runs.values())


def parse_predictions(log: str) -> dict[str, list[str]]:
    """{question url: [raw prediction text, ...]} in log order."""
    out: dict[str, list[str]] = {}
    for line in log.split("\n"):
        m = logs.GH_LINE.match(line.rstrip("\r"))
        if not m:
            continue
        p = PRED.search(m.group(2))
        if p:
            text = p.group(2).rstrip()
            out.setdefault(p.group(1), []).append(text[:-1] if text.endswith(".") and not text.endswith("..") else text)
    return out


def read_run(run: dict) -> list[dict]:
    jobs = json.loads(gh(f"repos/{REPO}/actions/runs/{run['id']}/jobs?filter=all&per_page=100"))["jobs"]
    rows = []
    for job in jobs:
        if job["name"] != "forecast" or job["conclusion"] not in ("success", "failure"):
            continue
        log = gh(f"repos/{REPO}/actions/jobs/{job['id']}/logs").decode("utf-8", errors="replace")
        preds = parse_predictions(log)
        models = MODEL_LINE.findall(log)
        fallback_lines = [l[29:250] for l in log.split("\n") if FALLBACK.search(l)][:20]
        for r in logs.parse_log(log, run["id"]):
            rows.append({"post_id": r.post_id, "url": r.url, "at": r.at, "run_id": r.run_id,
                         "job_id": job["id"], "text": r.text, "live": preds.get(r.url, []),
                         "models_in_run": models, "fallback_lines": fallback_lines})
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--known-runs", type=Path)
    args = ap.parse_args()
    runs = runs_since(START)
    print(f"{len(runs)} finished bot runs since {START}", flush=True)
    if args.known_runs:
        known, newest = set(), ""
        for line in args.known_runs.read_text().splitlines():
            r = json.loads(line)
            known.add(r["run_id"])
            newest = max(newest, r["at"])
        runs = [r for r in runs if r["id"] in known or r["created_at"] > newest[:19]]
        print(f"{len(runs)} runs to read (known forecast runs before {newest[:16]}, every run after)", flush=True)
    rows: list[dict] = []
    failed = []
    with cf.ThreadPoolExecutor(8) as pool:
        futs = {pool.submit(read_run, r): r for r in runs}
        for i, f in enumerate(cf.as_completed(futs)):
            try:
                rows += f.result()
            except Exception as e:
                failed.append((futs[f]["id"], str(e)[:120]))
            if i % 100 == 0:
                print(f"  {i}/{len(runs)} runs, {len(rows)} research texts", flush=True)
    rows.sort(key=lambda r: r["at"])
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Saved {len(rows)} research texts ({len({r['post_id'] for r in rows})} questions) to {OUT}; "
          f"{len(failed)} runs failed: {failed[:5]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
