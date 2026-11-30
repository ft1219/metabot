# Polymarket strategy lab (pretend money)

Updated 2026-11-30 21:27 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 40 | 12/40 | +23.7% | +$46.41 | 11 | 23 | too early |
| 2 | move_ai_clean | 29 | 9/29 | +19.4% | +$27.35 | 10 | 17 | too early |
| 3 | sure_thing | 5400 | 5005/5400 | -1.1% | -$287.90 | 24 | 190 | FAIL |
| 4 | safe_no_week | 1988 | 1873/1988 | -1.6% | -$155.89 | 25 | 444 | FAIL |
| 5 | follow_move | 952 | 569/952 | -6.5% | -$308.07 | 25 | 194 | FAIL |
| 6 | fade_move | 1058 | 351/1058 | -7.0% | -$372.21 | 25 | 214 | FAIL |
| 7 | follow_move_big | 420 | 267/420 | -9.6% | -$201.13 | 14 | 123 | too early |
| 8 | sports_underdog | 4167 | 1001/4167 | -11.2% | -$2330.93 | 23 | 67 | FAIL |
| 9 | follow_move_2 | 520 | 299/520 | -12.5% | -$324.69 | 14 | 192 | too early |
| 10 | weather_forecast | 1398 | 729/1398 | -19.0% | -$1310.26 | 23 | 169 | FAIL |
| 11 | follow_move_crypto | 171 | 87/171 | -22.9% | -$195.85 | 14 | 48 | too early |
| 12 | follow_move_cheap | 297 | 83/297 | -23.7% | -$352.49 | 14 | 148 | too early |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5755 | 2856/5755 | -4.4% | -$1243.93 | 25 | 238 | yardstick |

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
| 2026-11-30 | -$7.67 | -$21.11 | -$21.94 | +$17.75 | -$97.64 | -$145.63 | -$12.79 | +$5.24 | -$98.65 | -$37.08 | -$13.30 | -$146.43 |  | -$8.98 |
| 2026-11-29 | -$8.35 | -$3.35 | -$60.47 | +$17.20 | -$38.65 | -$21.35 | -$6.76 | -$214.85 | -$38.57 | -$81.88 | -$26.01 | -$51.20 |  | -$21.49 |
| 2026-11-28 | -$5.00 |  | -$16.26 | +$14.66 | -$0.98 | -$90.78 | +$13.85 | -$55.52 | -$0.98 | -$70.48 | +$4.46 | -$16.18 |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 | -$19.57 | -$12.19 | -$25.26 | -$33.01 | -$40.43 | -$79.67 | +$3.17 | -$70.09 | -$20.34 | -$43.18 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | +$17.37 | -$13.20 | -$106.69 | -$15.99 | -$37.54 | -$18.70 | -$35.00 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | +$107.49 | -$57.38 | +$17.58 | -$91.89 | -$48.91 | -$16.25 | -$28.35 |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 | -$4.80 | -$6.58 | +$6.07 | -$37.61 | +$3.56 | -$39.07 | +$7.51 | -$86.80 | +$4.91 | -$20.06 |  | -$24.16 |
| 2026-11-23 | -$25.00 | -$15.00 | +$27.45 | +$2.47 | -$41.97 | -$110.21 | +$1.85 | -$59.98 | -$47.22 | -$91.52 | -$38.17 | -$19.72 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | +$42.30 | -$26.18 | -$172.97 | -$3.52 | -$59.01 | -$8.55 | -$13.94 |  | -$214.44 |
| 2026-11-21 | +$7.00 | +$7.00 | -$28.79 | -$3.69 | -$10.88 | +$37.86 | -$13.12 | -$332.62 | +$11.35 | -$52.17 | -$8.79 | +$19.46 |  | -$197.98 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-30 move_ai: Will Bitcoin dip to $57,500 in November? -> Yes at 0.282 ($5.00)
- 2026-11-30 move_ai_clean: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 US song this week? -> Yes at 0.192 ($5.00)
- 2026-11-30 sure_thing: Exact Score: Ironi Tiberias 0 - 0 Hapoel Ramat Gan Givatayim FC? -> No at 0.952 ($5.00)
- 2026-11-30 safe_no_week: Will the lowest temperature in Miami be between 72-73°F on December 2? -> No at 0.922 ($5.00)
- 2026-11-30 follow_move: Will Robinhood Markets, Inc. (HOOD) hit (HIGH) $72.50 Week of November 30 2026? -> No at 0.522 ($5.00)
- 2026-11-30 fade_move: Will Robinhood Markets, Inc. (HOOD) hit (HIGH) $72.50 Week of November 30 2026? -> Yes at 0.557 ($5.00)
- 2026-11-30 follow_move_big: Will Robinhood Markets, Inc. (HOOD) hit (HIGH) $72.50 Week of November 30 2026? -> No at 0.522 ($5.00)
- 2026-11-30 sports_underdog: Blue Jackets vs. Penguins: O/U 4.5 -> Under at 0.213 ($5.00)
- 2026-11-30 follow_move_2: Will Robinhood Markets, Inc. (HOOD) hit (HIGH) $72.50 Week of November 30 2026? -> No at 0.522 ($5.00)
- 2026-11-30 weather_forecast: Will the lowest temperature in Los Angeles be between 56-57°F on December 2? -> No at 0.675 ($5.00)
- 2026-11-30 follow_move_crypto: Ethereum Up or Down on December 1? -> Down at 0.622 ($5.00)
- 2026-11-30 follow_move_cheap: Will Robinhood Markets, Inc. (HOOD) hit (HIGH) $70 Week of November 30 2026? -> No at 0.218 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 8 checks, $0.78 of OpenAI credit (limit $1.00 a day). Since the start: 99 checks ($10.08 spent in all); on 63 the AI beat the price by 5c or more and 63 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 27 of the 99 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 65 with a result: AI error 0.239, market price 0.213 (lower is better; always saying 50% scores 0.250); the AI was closer on 22.
- Checks where it saw no betting odds, 46 with a result: AI error 0.208, market price 0.183 (lower is better; always saying 50% scores 0.250); the AI was closer on 16.
34 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
19 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
