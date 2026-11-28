# Polymarket strategy lab (pretend money)

Updated 2026-11-28 21:27 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 22 | 8/22 | +47.1% | +$51.81 | 8 | 19 | too early |
| 2 | move_ai | 31 | 10/31 | +40.3% | +$62.43 | 9 | 23 | too early |
| 3 | sure_thing | 4851 | 4508/4851 | -0.8% | -$197.44 | 22 | 191 | FAIL |
| 4 | safe_no_week | 1709 | 1599/1709 | -2.3% | -$192.73 | 23 | 511 | FAIL |
| 5 | follow_move | 853 | 518/853 | -4.0% | -$171.79 | 23 | 201 | FAIL |
| 6 | fade_move | 946 | 314/946 | -4.3% | -$205.23 | 23 | 218 | FAIL |
| 7 | follow_move_2 | 422 | 249/422 | -8.9% | -$187.46 | 12 | 198 | too early |
| 8 | follow_move_big | 357 | 226/357 | -10.2% | -$181.58 | 12 | 120 | too early |
| 9 | sports_underdog | 3738 | 895/3738 | -11.4% | -$2115.29 | 21 | 78 | FAIL |
| 10 | follow_move_cheap | 232 | 74/232 | -13.3% | -$154.86 | 12 | 146 | too early |
| 11 | weather_forecast | 1257 | 653/1257 | -19.1% | -$1183.37 | 21 | 166 | FAIL |
| 12 | follow_move_crypto | 145 | 74/145 | -21.6% | -$156.54 | 12 | 46 | too early |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5079 | 2516/5079 | -4.8% | -$1211.42 | 23 | 338 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **sure_thing**: Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week**: Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move**: After a traded 10c+ move in a day, buy the side that went up.
- **fade_move**: After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_2**: Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **follow_move_big**: follow_move, only after a 20c+ move in a day (from 17 Nov).
- **sports_underdog**: Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **follow_move_cheap**: follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **weather_forecast**: Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto**: follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | sure_thing | safe_no_week | follow_move | fade_move | follow_move_2 | follow_move_big | sports_underdog | follow_move_cheap | weather_forecast | follow_move_crypto | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-28 |  | -$5.00 | -$8.21 | +$12.76 | -$0.98 | -$90.78 | -$0.98 | +$13.85 | -$49.49 | -$16.18 | -$62.56 | +$4.46 |  | -$58.26 |
| 2026-11-27 | +$27.14 | +$22.14 | -$19.57 | -$12.19 | -$25.26 | -$33.01 | +$3.17 | -$40.43 | -$79.67 | -$43.18 | -$70.09 | -$20.34 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | +$17.37 | -$15.99 | -$13.20 | -$106.69 | -$35.00 | -$37.54 | -$18.70 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | +$107.49 | -$91.89 | -$57.38 | +$17.58 | -$28.35 | -$48.91 | -$16.25 |  | -$14.93 |
| 2026-11-24 | -$2.27 | -$13.69 | -$4.80 | -$6.58 | +$6.07 | -$37.61 | +$7.51 | +$3.56 | -$39.07 | -$20.06 | -$86.80 | +$4.91 |  | -$24.16 |
| 2026-11-23 | -$15.00 | -$25.00 | +$27.45 | +$2.47 | -$41.97 | -$110.21 | -$47.22 | +$1.85 | -$59.98 | -$19.72 | -$91.52 | -$38.17 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | +$42.30 | -$3.52 | -$26.18 | -$172.97 | -$13.94 | -$59.01 | -$8.55 |  | -$214.44 |
| 2026-11-21 | +$7.00 | +$7.00 | -$28.79 | -$3.69 | -$10.88 | +$37.86 | +$11.35 | -$13.12 | -$332.62 | +$19.46 | -$52.17 | -$8.79 |  | -$197.98 |
| 2026-11-20 | +$19.22 | +$61.26 | -$19.18 | -$1.99 | +$40.01 | +$18.12 | +$49.66 | +$26.21 | -$79.83 | +$30.74 | -$72.63 | -$28.74 |  | -$51.48 |
| 2026-11-19 |  |  | -$35.23 | -$10.58 | -$76.17 | +$186.86 | -$96.44 | -$66.89 | -$302.39 | -$32.37 | -$20.99 | -$16.30 |  | -$31.84 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-28 move_ai_clean: Will the price of Ethereum be above $1,800 on December 4? -> Yes at 0.141 ($5.00)
- 2026-11-28 move_ai: Will the price of Ethereum be above $1,800 on December 4? -> Yes at 0.141 ($5.00)
- 2026-11-28 sure_thing: Boise State vs. Colorado State -> Boise State at 0.933 ($5.00)
- 2026-11-28 safe_no_week: Will the highest temperature in Jeddah be 32°C on November 30? -> No at 0.973 ($5.00)
- 2026-11-28 follow_move: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? -> Yes at 0.462 ($5.00)
- 2026-11-28 fade_move: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? -> No at 0.572 ($5.00)
- 2026-11-28 follow_move_2: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? -> Yes at 0.462 ($5.00)
- 2026-11-28 follow_move_big: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? -> Yes at 0.462 ($5.00)
- 2026-11-28 sports_underdog: Will Deportivo Madryn vs. Gimnasia y Esgrima de Jujuy end in a draw? -> Yes at 0.259 ($5.00)
- 2026-11-28 follow_move_cheap: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? -> Yes at 0.462 ($5.00)
- 2026-11-28 weather_forecast: Will the lowest temperature in Amsterdam be 2°C on November 29? -> No at 0.652 ($5.00)
- 2026-11-28 follow_move_crypto: Will the price of Bitcoin be between $58,000 and $60,000 on December 4? -> No at 0.812 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 8 checks, $0.79 of OpenAI credit (limit $1.00 a day). Since the start: 82 checks ($8.32 spent in all); on 54 the AI beat the price by 5c or more and 54 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 21 of the 82 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 48 with a result: AI error 0.274, market price 0.240 (lower is better; always saying 50% scores 0.250); the AI was closer on 16.
- Checks where it saw no betting odds, 35 with a result: AI error 0.256, market price 0.224 (lower is better; always saying 50% scores 0.250); the AI was closer on 12.
34 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

2 near-gaps recorded (full sets within a few cents of their payout). Cheapest: Elon Musk Net Worth on November 30? (yes), 0.999 for a $1 payout.

Runs in the last 24 hours: 37 (0 with a problem).
21 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
