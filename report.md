# Polymarket strategy lab (pretend money)

Updated 2026-12-01 06:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 47 | 14/47 | +10.9% | +$25.19 | 12 | 17 | too early |
| 2 | move_ai_clean | 34 | 10/34 | +5.7% | +$9.39 | 11 | 13 | too early |
| 3 | sure_thing | 5490 | 5087/5490 | -1.1% | -$294.33 | 25 | 208 | FAIL |
| 4 | safe_no_week | 2046 | 1929/2046 | -1.5% | -$154.66 | 26 | 416 | FAIL |
| 5 | follow_move | 979 | 586/979 | -6.3% | -$308.45 | 26 | 175 | FAIL |
| 6 | fade_move | 1086 | 358/1086 | -8.3% | -$452.82 | 26 | 195 | FAIL |
| 7 | follow_move_big | 441 | 283/441 | -8.6% | -$188.75 | 15 | 115 | FAIL |
| 8 | sports_underdog | 4238 | 1023/4238 | -10.9% | -$2292.11 | 24 | 34 | FAIL |
| 9 | follow_move_2 | 548 | 317/548 | -11.9% | -$324.63 | 15 | 172 | FAIL |
| 10 | weather_forecast | 1424 | 742/1424 | -19.1% | -$1341.72 | 24 | 152 | FAIL |
| 11 | follow_move_crypto | 175 | 91/175 | -21.5% | -$187.94 | 15 | 49 | FAIL |
| 12 | follow_move_cheap | 318 | 88/318 | -24.4% | -$388.63 | 15 | 131 | FAIL |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5860 | 2915/5860 | -4.2% | -$1213.05 | 26 | 245 | yardstick |

What each one does:

- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **sure_thing**: Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week**: Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move**: After a traded 10c+ move in a day, buy the side that went up.
- **fade_move**: After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_big**: follow_move, only after a 20c+ move in a day (from 17 Nov).
- **sports_underdog**: Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **follow_move_2**: Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **weather_forecast**: Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto**: follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap**: follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai | move_ai_clean | sure_thing | safe_no_week | follow_move | fade_move | follow_move_big | sports_underdog | follow_move_2 | weather_forecast | follow_move_crypto | follow_move_cheap | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-01 | -$17.96 | -$12.96 | +$0.79 | -$3.30 | +$4.71 | -$61.71 | +$19.23 | -$4.48 | +$5.15 | -$7.30 | +$7.90 | -$17.30 |  | +$48.78 |
| 2026-11-30 | -$10.93 | -$26.11 | -$29.17 | +$22.27 | -$102.73 | -$164.54 | -$19.64 | +$48.55 | -$103.74 | -$61.24 | -$13.30 | -$165.27 |  | -$26.88 |
| 2026-11-29 | -$8.35 | -$3.35 | -$60.47 | +$17.20 | -$38.65 | -$21.35 | -$6.76 | -$214.85 | -$38.57 | -$81.88 | -$26.01 | -$51.20 |  | -$21.49 |
| 2026-11-28 | -$5.00 |  | -$16.26 | +$14.66 | -$0.98 | -$90.78 | +$13.85 | -$55.52 | -$0.98 | -$70.48 | +$4.46 | -$16.18 |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 | -$19.57 | -$12.19 | -$25.26 | -$33.01 | -$40.43 | -$79.67 | +$3.17 | -$70.09 | -$20.34 | -$43.18 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | +$17.37 | -$13.20 | -$106.69 | -$15.99 | -$37.54 | -$18.70 | -$35.00 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | +$107.49 | -$57.38 | +$17.58 | -$91.89 | -$48.91 | -$16.25 | -$28.35 |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 | -$4.80 | -$6.58 | +$6.07 | -$37.61 | +$3.56 | -$39.07 | +$7.51 | -$86.80 | +$4.91 | -$20.06 |  | -$24.16 |
| 2026-11-23 | -$25.00 | -$15.00 | +$27.45 | +$2.47 | -$41.97 | -$110.21 | +$1.85 | -$59.98 | -$47.22 | -$91.52 | -$38.17 | -$19.72 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | +$42.30 | -$26.18 | -$172.97 | -$3.52 | -$59.01 | -$8.55 | -$13.94 |  | -$214.44 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-30 move_ai: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-11-30 move_ai_clean: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-12-01 sure_thing: Exact Score: Mansfield Town FC 0 - 0 Stockport County FC? -> No at 0.962 ($5.00)
- 2026-12-01 safe_no_week: Will Dominic Sessa be nominated for Best Actor – Musical or Comedy at the 84th Golden Globes? -> No at 0.941 ($5.00)
- 2026-12-01 follow_move: Will Bitcoin dip to $56,000 November 30-December 6? -> No at 0.752 ($5.00)
- 2026-12-01 fade_move: Will Bitcoin dip to $56,000 November 30-December 6? -> Yes at 0.262 ($5.00)
- 2026-12-01 follow_move_big: Will Ethereum dip to $1,600 November 30-December 6? -> No at 0.582 ($5.00)
- 2026-12-01 sports_underdog: Angers: Samira De Stefano vs Mina Hodzic -> Mina Hodzic at 0.229 ($5.00)
- 2026-12-01 follow_move_2: Will Bitcoin dip to $56,000 November 30-December 6? -> No at 0.752 ($5.00)
- 2026-12-01 weather_forecast: Will the lowest temperature in Amsterdam be 7°C on December 2? -> No at 0.642 ($5.00)
- 2026-12-01 follow_move_crypto: Will Bitcoin dip to $56,000 November 30-December 6? -> No at 0.752 ($5.00)
- 2026-12-01 follow_move_cheap: Will ISM Manufacturing PMI be between 54.0 and 54.9 in November? -> Yes at 0.462 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 4 checks, $0.38 of OpenAI credit (limit $1.00 a day). Since the start: 104 checks ($10.58 spent in all); on 64 the AI beat the price by 5c or more and 64 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 28 of the 104 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 75 with a result: AI error 0.264, market price 0.191 (lower is better; always saying 50% scores 0.250); the AI was closer on 25.
- Checks where it saw no betting odds, 54 with a result: AI error 0.238, market price 0.163 (lower is better; always saying 50% scores 0.250); the AI was closer on 18.
29 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
18 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
