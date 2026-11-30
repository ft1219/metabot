# Polymarket strategy lab (pretend money)

Updated 2026-11-30 14:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 24 | 9/24 | +40.5% | +$48.46 | 9 | 22 | too early |
| 2 | move_ai | 34 | 11/34 | +31.9% | +$54.08 | 10 | 28 | too early |
| 3 | sure_thing | 5331 | 4945/5331 | -1.0% | -$259.18 | 24 | 182 | FAIL |
| 4 | safe_no_week | 1890 | 1778/1890 | -1.7% | -$162.64 | 25 | 506 | FAIL |
| 5 | follow_move | 903 | 540/903 | -5.8% | -$261.14 | 25 | 227 | FAIL |
| 6 | fade_move | 998 | 333/998 | -6.1% | -$306.05 | 25 | 258 | FAIL |
| 7 | follow_move_big | 381 | 241/381 | -10.0% | -$190.34 | 14 | 152 | too early |
| 8 | sports_underdog | 4124 | 985/4124 | -11.8% | -$2415.83 | 23 | 52 | FAIL |
| 9 | follow_move_2 | 471 | 270/471 | -11.8% | -$277.68 | 14 | 225 | too early |
| 10 | weather_forecast | 1373 | 714/1373 | -19.4% | -$1314.42 | 23 | 184 | FAIL |
| 11 | follow_move_cheap | 272 | 80/272 | -19.6% | -$266.00 | 14 | 155 | too early |
| 12 | follow_move_crypto | 159 | 79/159 | -24.2% | -$192.55 | 14 | 54 | too early |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5680 | 2819/5680 | -4.4% | -$1234.90 | 25 | 233 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **sure_thing**: Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week**: Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move**: After a traded 10c+ move in a day, buy the side that went up.
- **fade_move**: After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_big**: follow_move, only after a 20c+ move in a day (from 17 Nov).
- **sports_underdog**: Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **follow_move_2**: Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **weather_forecast**: Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_cheap**: follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **follow_move_crypto**: follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | sure_thing | safe_no_week | follow_move | fade_move | follow_move_big | sports_underdog | follow_move_2 | weather_forecast | follow_move_cheap | follow_move_crypto | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 |  |  | +$6.77 | +$11.00 | -$50.70 | -$79.48 | -$2.00 | -$79.66 | -$51.65 | -$41.25 | -$59.94 | -$10.00 |  | +$0.05 |
| 2026-11-29 | -$3.35 | -$8.35 | -$60.47 | +$17.20 | -$38.65 | -$21.35 | -$6.76 | -$214.85 | -$38.57 | -$81.88 | -$51.20 | -$26.01 |  | -$21.49 |
| 2026-11-28 |  | -$5.00 | -$16.26 | +$14.66 | -$0.98 | -$90.78 | +$13.85 | -$55.52 | -$0.98 | -$70.48 | -$16.18 | +$4.46 |  | -$60.29 |
| 2026-11-27 | +$27.14 | +$22.14 | -$19.57 | -$12.19 | -$25.26 | -$33.01 | -$40.43 | -$79.67 | +$3.17 | -$70.09 | -$43.18 | -$20.34 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | +$17.37 | -$13.20 | -$106.69 | -$15.99 | -$37.54 | -$35.00 | -$18.70 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | +$107.49 | -$57.38 | +$17.58 | -$91.89 | -$48.91 | -$28.35 | -$16.25 |  | -$14.93 |
| 2026-11-24 | -$2.27 | -$13.69 | -$4.80 | -$6.58 | +$6.07 | -$37.61 | +$3.56 | -$39.07 | +$7.51 | -$86.80 | -$20.06 | +$4.91 |  | -$24.16 |
| 2026-11-23 | -$15.00 | -$25.00 | +$27.45 | +$2.47 | -$41.97 | -$110.21 | +$1.85 | -$59.98 | -$47.22 | -$91.52 | -$19.72 | -$38.17 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | +$42.30 | -$26.18 | -$172.97 | -$3.52 | -$59.01 | -$13.94 | -$8.55 |  | -$214.44 |
| 2026-11-21 | +$7.00 | +$7.00 | -$28.79 | -$3.69 | -$10.88 | +$37.86 | -$13.12 | -$332.62 | +$11.35 | -$52.17 | +$19.46 | -$8.79 |  | -$197.98 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-30 move_ai_clean: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 US song this week? -> Yes at 0.192 ($5.00)
- 2026-11-30 move_ai: NVIDIA (NVDA) Up or Down on November 30? -> Up at 0.271 ($5.00)
- 2026-11-30 sure_thing: Spread: Daejeon Citizen FC (-1.5) -> Johor Darul Ta'zim at 0.962 ($5.00)
- 2026-11-30 safe_no_week: Will Apple (AAPL) finish week of November 30 above $375? -> No at 0.971 ($5.00)
- 2026-11-30 follow_move: Russell 2000 (RUT) Up or Down on November 30? -> Up at 0.691 ($5.00)
- 2026-11-30 fade_move: Rocket Lab (RKLB) Up or Down on November 30? -> Down at 0.108 ($5.00)
- 2026-11-30 follow_move_big: Will there be 2 earthquakes of 6.5 or above magnitude worldwide? -> Yes at 0.452 ($5.00)
- 2026-11-30 sports_underdog: Valorant: Pcific Esports vs Beşiktaş Esports (BO3) - VCT EMEA Kickoff: Türkiye - Qualifier Group B -> Pcific Esports at 0.310 ($5.00)
- 2026-11-30 follow_move_2: Russell 2000 (RUT) Up or Down on November 30? -> Up at 0.691 ($5.00)
- 2026-11-30 weather_forecast: Will the lowest temperature in Tel Aviv be 14°C on December 2? -> No at 0.632 ($5.00)
- 2026-11-30 follow_move_cheap: Will Tesla, Inc. (TSLA) hit (HIGH) $427.50 Week of November 30 2026? -> Yes at 0.492 ($5.00)
- 2026-11-30 follow_move_crypto: Will the price of XRP be above $0.90 on December 4? -> Yes at 0.732 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 6 checks, $0.57 of OpenAI credit (limit $1.00 a day). Since the start: 97 checks ($9.86 spent in all); on 62 the AI beat the price by 5c or more and 62 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 26 of the 97 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 56 with a result: AI error 0.260, market price 0.229 (lower is better; always saying 50% scores 0.250); the AI was closer on 20.
- Checks where it saw no betting odds, 39 with a result: AI error 0.231, market price 0.206 (lower is better; always saying 50% scores 0.250); the AI was closer on 15.
41 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
19 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
