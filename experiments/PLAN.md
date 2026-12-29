# Next-season bot test: rules fixed before any result (written 2026-12-29)

Throwaway work on branch claude/project-thread-wijd1i. Nothing here posts to
Metaculus; only questions that have already resolved are forecast.

## Data
Every main-tournament and MiniBench question the bot forecast since
2026-11-17 06:53 UTC (ChatGPT web search live) that has resolved (not
annulled). For each question: the research text exactly as the bot logged it,
the date it forecast ("Today is" is set to that day), and the bot's own five
live predictions read back from the same log (main: Claude Fable 5.2;
MiniBench: GPT-6 Sol).

Leak guards: no new searching (research is the logged text only); Claude
models get the forecast date and the Claude API does not add the real date;
no OpenAI model is re-run (OpenAI injects the real date), so GPT-6 Sol enters
only through its live, pre-resolution forecasts.

## Score
Per question, Metaculus-style baseline (log) score of the aggregated forecast
(newstest/scoring.py), aggregated as the library does (binary median, MC mean,
numeric median CDF). Comparisons are paired on the same questions.

## Arms that cost money (Claude API credit)
- fable: Fable 5.2 re-run with today's prompts, 5 predictions. On MiniBench
  questions (gives a Fable baseline there) and on up to 30 main questions (a
  check that re-runs score like the live forecasts).
- opus56: Claude Opus 5.6, effort high, 5 predictions, today's prompts. All questions.
Spending cap for the whole test: $75 of Claude credit (about $40 before the
credit renews on 3 Jan, the rest after), leaving the live bot at least $55 in
January. Parser calls (GPT-6 Luna) on the free OpenAI credit.

## Hypotheses, each against the current setup ("current" = live Fable on main
questions, the fable re-run on MiniBench questions)
- H1 Opus 5.6 instead of Fable.
- H2 Mix: 3 Fable + 2 live GPT-6 Sol predictions vs 3 Fable (MiniBench only).
- H3 Mix: 5 Fable + 5 Opus 5.6 predictions vs 5 Fable.
- H4 Mean instead of median of the 5 Fable predictions (binary only).
- H5 Clamp binary forecasts to 3%..97% instead of 1%..99% (binary only).

## Decision rule
A change is adopted only if, on the questions it affects (at least 40), its
mean paired score difference is above zero with Holm-adjusted two-sided
p < 0.05 across H1-H5 (paired t-test), and it keeps the main tournament under
the $95/month Claude limit. If none passes, the current setup stays and that
is reported plainly. Verdict once, after the January wave (about 13-15 Jan),
on every question resolved by then; earlier looks only check the pipeline.

## Amendment 1 (2026-12-29 10:15 UTC, before any comparison was computed)
Measured costs on a 2-question pipeline check: Fable 5 predictions ~$0.52 per
question, Opus 5.6 ~$0.17. 173 questions have resolved (45 main, 128 MiniBench).
To fit the money:
- MiniBench questions get 3 Fable predictions (arm fable3), not 5, on as many
  as the budget allows. There, "current" is those 3; H1 compares Opus 5.6's
  first 3 predictions with them, so both sides have 3.
- H3 is equal-sized and main-only: 3 live Fable + 2 Opus 5.6 vs 5 live Fable.
- The fable (5) re-run is kept to ~15 main questions as the pipeline check.
- Cap raised to $90 (at most ~$45 before 3 Jan from the December credit, which
  would otherwise expire, and ~$45 after); the live bot keeps at least $55 of
  January credit, about twice what it needs from 25 Jan to 2 Feb.
