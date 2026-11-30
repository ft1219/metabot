"""
Throwaway, read-only: the Fall FutureEval leaderboard (project 33121) for
Metaculus's model reference bots and our own bot, plus OpenRouter's public
prices for the models we could switch to. Prints names, ranks, scores and
prices only.
"""
import json
import os
import time
import urllib.error
import urllib.request

TOKEN = os.environ["METACULUS_TOKEN"]


def get(url, auth=True):
    for _ in range(3):
        time.sleep(3)
        headers = {"Accept": "application/json"}
        if auth:
            headers["Authorization"] = f"Token {TOKEN}"
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return r.status, json.loads(r.read() or b"null")
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(60)
                continue
            return e.code, None
    return 429, None


status, body = get("https://www.metaculus.com/api/leaderboards/project/33121/")
lbs = body if isinstance(body, list) else [body] if body else []
for lb in lbs:
    ents = lb.get("entries") or []
    print(f"== LB {lb.get('name')!r} primary={lb.get('is_primary_leaderboard')} entries={len(ents)} HTTP {status}")
    for e in ents:
        u = e.get("user") or {}
        name = u.get("username") or e.get("aggregation_method") or ""
        is_ref = name.startswith("metac-") or "reference" in name.lower() or u.get("id") == 310656 or name == "ai"
        if is_ref or (e.get("rank") or 999) <= 10:
            print(f"LB\t{e.get('rank')}\t{name}\t{round(e.get('score') or 0, 1)}\tq={e.get('contribution_count')}\tcov={round(e.get('coverage') or 0, 2)}\tprize={e.get('prize')}")

status, body = get("https://openrouter.ai/api/v1/models", auth=False)
want = ("anthropic/claude", "openai/gpt-6", "google/gemini-3.8", "google/gemini-4", "deepseek/", "x-ai/grok", "moonshotai/", "qwen/qwen3")
for m in sorted((body or {}).get("data", []), key=lambda m: m["id"]):
    if m["id"].startswith(want):
        p = m.get("pricing") or {}
        per_m = lambda k: round(float(p.get(k) or 0) * 1e6, 3)
        print(f"PRICE\t{m['id']}\tin {per_m('prompt')}\tout {per_m('completion')}\tctx {m.get('context_length')}")
