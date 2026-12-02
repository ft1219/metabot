# Polymarket strategy lab (pretend money)

Updated 2026-12-02 04:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 55 | 18/55 | +9.0% | +$24.47 | 12 | 10 | too early |
| 2 | move_ai_clean | 40 | 12/40 | +0.3% | +$0.55 | 11 | 8 | too early |
| 3 | sure_thing | 5747 | 5326/5747 | -1.1% | -$304.76 | 26 | 199 | FAIL |
| 4 | safe_no_week | 2190 | 2070/2190 | -1.3% | -$141.39 | 27 | 354 | FAIL |
| 5 | follow_move | 1043 | 632/1043 | -4.9% | -$256.68 | 27 | 158 | FAIL |
| 6 | follow_move_big | 497 | 327/497 | -5.7% | -$141.39 | 16 | 100 | FAIL |
| 7 | follow_move_2 | 612 | 363/612 | -8.9% | -$272.65 | 16 | 155 | FAIL |
| 8 | fade_move | 1159 | 374/1159 | -10.7% | -$618.35 | 27 | 180 | FAIL |
| 9 | sports_underdog | 4425 | 1069/4425 | -10.8% | -$2368.96 | 25 | 63 | FAIL |
| 10 | weather_forecast | 1489 | 780/1489 | -18.9% | -$1384.15 | 25 | 141 | FAIL |
| 11 | follow_move_crypto | 187 | 99/187 | -19.4% | -$181.78 | 15 | 56 | FAIL |
| 12 | follow_move_cheap | 356 | 100/356 | -23.3% | -$415.55 | 16 | 111 | FAIL |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 6118 | 3045/6118 | -3.9% | -$1195.70 | 27 | 241 | yardstick |

What each one does:

- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **sure_thing**: Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week**: Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move**: After a traded 10c+ move in a day, buy the side that went up.
- **follow_move_big**: follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2**: Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **fade_move**: After a traded 10c+ move in a day, buy the side that went down.
- **sports_underdog**: Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **weather_forecast**: Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto**: follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap**: follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai | move_ai_clean | sure_thing | safe_no_week | follow_move | follow_move_big | follow_move_2 | fade_move | sports_underdog | weather_forecast | follow_move_crypto | follow_move_cheap | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-02 |  |  | +$12.62 | -$1.56 | -$1.43 | +$3.57 | -$1.43 | -$16.90 | -$56.58 | +$3.55 |  | -$5.00 |  | +$80.91 |
| 2026-12-01 | -$18.68 | -$21.80 | -$22.27 | +$11.53 | +$57.91 | +$63.02 | +$58.56 | -$210.34 | -$24.76 | -$53.28 | +$14.07 | -$39.21 |  | -$14.77 |
| 2026-11-30 | -$10.93 | -$26.11 | -$29.17 | +$22.27 | -$102.73 | -$19.64 | -$103.74 | -$164.54 | +$48.55 | -$61.24 | -$13.30 | -$165.27 |  | -$26.88 |
| 2026-11-29 | -$8.35 | -$3.35 | -$60.47 | +$17.20 | -$38.65 | -$6.76 | -$38.57 | -$21.35 | -$214.85 | -$81.88 | -$26.01 | -$51.20 |  | -$21.49 |
| 2026-11-28 | -$5.00 |  | -$16.26 | +$14.66 | -$0.98 | +$13.85 | -$0.98 | -$90.78 | -$55.52 | -$70.48 | +$4.46 | -$16.18 |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 | -$19.57 | -$12.19 | -$25.26 | -$40.43 | +$3.17 | -$33.01 | -$79.67 | -$70.09 | -$20.34 | -$43.18 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | -$13.20 | -$15.99 | +$17.37 | -$106.69 | -$37.54 | -$18.70 | -$35.00 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | -$57.38 | -$91.89 | +$107.49 | +$17.58 | -$48.91 | -$16.25 | -$28.35 |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 | -$4.80 | -$6.58 | +$6.07 | +$3.56 | +$7.51 | -$37.61 | -$39.07 | -$86.80 | +$4.91 | -$20.06 |  | -$24.16 |
| 2026-11-23 | -$25.00 | -$15.00 | +$27.45 | +$2.47 | -$41.97 | +$1.85 | -$47.22 | -$110.21 | -$59.98 | -$91.52 | -$38.17 | -$19.72 |  | +$82.59 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-02 move_ai: Will the price of XRP be above $0.90 on December 4? -> No at 0.208 ($5.00)
- 2026-12-02 move_ai_clean: Will the price of XRP be above $0.90 on December 4? -> No at 0.208 ($5.00)
- 2026-12-02 sure_thing: Exact Score: New England Revolution 0 - 0 Philadelphia Union? -> No at 0.952 ($5.00)
- 2026-12-02 safe_no_week: Will the lowest temperature in Helsinki be 3°C on December 3? -> No at 0.941 ($5.00)
- 2026-12-02 follow_move: Will Tesla (TSLA) close at >$420 on the final day of trading of the week of Nov 30 – Dec 4? -> Yes at 0.532 ($5.00)
- 2026-12-02 follow_move_big: Solana Up or Down on December 2? -> Down at 0.782 ($5.00)
- 2026-12-02 follow_move_2: Will Tesla (TSLA) close at >$420 on the final day of trading of the week of Nov 30 – Dec 4? -> Yes at 0.532 ($5.00)
- 2026-12-02 fade_move: Will Tesla (TSLA) close at >$420 on the final day of trading of the week of Nov 30 – Dec 4? -> No at 0.572 ($5.00)
- 2026-12-02 sports_underdog: Valorant: 雨のち晴れ vs REJECT (BO3) - VCT Pacific Kickoff: Japan - Qualifier Playoffs -> 雨のち晴れ at 0.198 ($5.00)
- 2026-12-01 weather_forecast: Will the highest temperature in Los Angeles be between 66-67°F on December 3? -> No at 0.432 ($5.00)
- 2026-12-02 follow_move_crypto: Dogecoin Up or Down on December 2? -> Down at 0.722 ($5.00)
- 2026-12-02 follow_move_cheap: Will China’s CPI increase by between 0.7% and 0.8% over the 12 month period ending in November 2026? -> Yes at 0.250 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 3 checks, $0.28 of OpenAI credit (limit $1.00 a day). Since the start: 112 checks ($11.31 spent in all); on 65 the AI beat the price by 5c or more and 65 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 29 of the 112 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 82 with a result: AI error 0.270, market price 0.201 (lower is better; always saying 50% scores 0.250); the AI was closer on 28.
- Checks where it saw no betting odds, 58 with a result: AI error 0.257, market price 0.181 (lower is better; always saying 50% scores 0.250); the AI was closer on 19.
30 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
16 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
