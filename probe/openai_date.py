"""
Throwaway: does GPT-6 Sol know today's real date even when the prompt names
another one? Prints only the model's short answers. No keys.
"""
import json
import os
import urllib.request

KEY = os.environ["OPENAI_API_KEY"]


def ask(messages, model="gpt-6-sol"):
    body = {"model": model, "messages": messages, "reasoning_effort": "low"}
    req = urllib.request.Request("https://api.openai.com/v1/chat/completions", data=json.dumps(body).encode(),
                                 headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())["choices"][0]["message"]["content"].strip()[:200]
    except urllib.error.HTTPError as e:
        return f"HTTP {e.code}"


Q = "What is today's date? Answer with the date only, YYYY-MM-DD, then one short line saying where you got it."
for name, msgs in {
    "no date given": [{"role": "user", "content": Q}],
    "user prompt says 2026-11-17": [{"role": "user", "content": "Today is 2026-11-17.\n" + Q}],
    "developer says 2026-11-17": [{"role": "developer", "content": "The current date is 2026-11-17."}, {"role": "user", "content": Q}],
    "system says 2026-11-17": [{"role": "system", "content": "The current date is 2026-11-17."}, {"role": "user", "content": Q}],
}.items():
    for model in ("gpt-6-sol", "gpt-6-luna"):
        print(f"{model} | {name}: {ask(msgs, model)!r}")
