# Polymarket strategy lab (pretend money)

Updated 2026-12-01 22:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 54 | 18/54 | +11.1% | +$29.47 | 12 | 10 | too early |
| 2 | move_ai_clean | 39 | 12/39 | +2.9% | +$5.55 | 11 | 8 | too early |
| 3 | sure_thing | 5651 | 5232/5651 | -1.1% | -$324.78 | 25 | 225 | FAIL |
| 4 | safe_no_week | 2154 | 2035/2154 | -1.3% | -$144.51 | 26 | 383 | FAIL |
| 5 | follow_move | 1035 | 625/1035 | -5.1% | -$265.00 | 26 | 157 | FAIL |
| 6 | follow_move_big | 491 | 321/491 | -6.2% | -$151.28 | 15 | 99 | FAIL |
| 7 | follow_move_2 | 604 | 356/604 | -9.3% | -$280.97 | 15 | 154 | FAIL |
| 8 | fade_move | 1147 | 373/1147 | -10.0% | -$572.43 | 26 | 179 | FAIL |
| 9 | sports_underdog | 4370 | 1059/4370 | -10.5% | -$2281.22 | 24 | 68 | FAIL |
| 10 | weather_forecast | 1469 | 768/1469 | -19.0% | -$1375.46 | 24 | 160 | FAIL |
| 11 | follow_move_crypto | 187 | 99/187 | -19.4% | -$181.78 | 15 | 52 | FAIL |
| 12 | follow_move_cheap | 354 | 100/354 | -22.9% | -$405.55 | 15 | 111 | FAIL |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 6039 | 2998/6039 | -4.3% | -$1288.73 | 26 | 248 | yardstick |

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
| 2026-12-01 | -$13.68 | -$16.80 | -$29.66 | +$6.86 | +$48.16 | +$56.70 | +$48.81 | -$181.32 | +$6.40 | -$41.04 | +$14.07 | -$34.21 |  | -$26.90 |
| 2026-11-30 | -$10.93 | -$26.11 | -$29.17 | +$22.27 | -$102.73 | -$19.64 | -$103.74 | -$164.54 | +$48.55 | -$61.24 | -$13.30 | -$165.27 |  | -$26.88 |
| 2026-11-29 | -$8.35 | -$3.35 | -$60.47 | +$17.20 | -$38.65 | -$6.76 | -$38.57 | -$21.35 | -$214.85 | -$81.88 | -$26.01 | -$51.20 |  | -$21.49 |
| 2026-11-28 | -$5.00 |  | -$16.26 | +$14.66 | -$0.98 | +$13.85 | -$0.98 | -$90.78 | -$55.52 | -$70.48 | +$4.46 | -$16.18 |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 | -$19.57 | -$12.19 | -$25.26 | -$40.43 | +$3.17 | -$33.01 | -$79.67 | -$70.09 | -$20.34 | -$43.18 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | -$13.20 | -$15.99 | +$17.37 | -$106.69 | -$37.54 | -$18.70 | -$35.00 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | -$57.38 | -$91.89 | +$107.49 | +$17.58 | -$48.91 | -$16.25 | -$28.35 |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 | -$4.80 | -$6.58 | +$6.07 | +$3.56 | +$7.51 | -$37.61 | -$39.07 | -$86.80 | +$4.91 | -$20.06 |  | -$24.16 |
| 2026-11-23 | -$25.00 | -$15.00 | +$27.45 | +$2.47 | -$41.97 | +$1.85 | -$47.22 | -$110.21 | -$59.98 | -$91.52 | -$38.17 | -$19.72 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | -$26.18 | -$3.52 | +$42.30 | -$172.97 | -$59.01 | -$8.55 | -$13.94 |  | -$214.44 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-30 move_ai: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-11-30 move_ai_clean: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-12-01 sure_thing: Exact Score: FC Eindhoven 1 - 1 KVV Quick Boys? -> No at 0.933 ($5.00)
- 2026-12-01 safe_no_week: Will the price of Ethereum be between $1,900 and $2,000 on December 8? -> No at 0.984 ($5.00)
- 2026-12-01 follow_move: Bitcoin Up or Down on December 2? -> Down at 0.632 ($5.00)
- 2026-12-01 follow_move_big: Will the price of Bitcoin be between $60,000 and $62,000 on December 3? -> Yes at 0.382 ($5.00)
- 2026-12-01 follow_move_2: Bitcoin Up or Down on December 2? -> Down at 0.632 ($5.00)
- 2026-12-01 fade_move: Bitcoin Up or Down on December 2? -> Up at 0.392 ($5.00)
- 2026-12-01 sports_underdog: Sharks vs. Devils -> Sharks at 0.310 ($5.00)
- 2026-12-01 weather_forecast: Will the highest temperature in Istanbul be 8°C on December 3? -> No at 0.422 ($5.00)
- 2026-12-01 follow_move_crypto: Bitcoin Up or Down on December 2? -> Down at 0.632 ($5.00)
- 2026-12-01 follow_move_cheap: Will the price of XRP be between $0.90 and $1.00 on December 7? -> Yes at 0.502 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 9 checks, $0.83 of OpenAI credit (limit $1.00 a day). Since the start: 109 checks ($11.03 spent in all); on 64 the AI beat the price by 5c or more and 64 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 29 of the 109 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 81 with a result: AI error 0.267, market price 0.199 (lower is better; always saying 50% scores 0.250); the AI was closer on 28.
- Checks where it saw no betting odds, 57 with a result: AI error 0.253, market price 0.177 (lower is better; always saying 50% scores 0.250); the AI was closer on 19.
28 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
16 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
