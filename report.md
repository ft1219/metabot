# Polymarket strategy lab (pretend money)

Updated 2026-11-30 04:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 24 | 9/24 | +40.5% | +$48.46 | 9 | 22 | too early |
| 2 | move_ai | 34 | 11/34 | +31.9% | +$54.08 | 10 | 26 | too early |
| 3 | sure_thing | 5273 | 4891/5273 | -1.0% | -$270.21 | 24 | 130 | FAIL |
| 4 | safe_no_week | 1828 | 1717/1828 | -1.9% | -$170.07 | 25 | 502 | FAIL |
| 5 | follow_move | 879 | 530/879 | -4.9% | -$216.05 | 25 | 217 | FAIL |
| 6 | fade_move | 973 | 324/973 | -5.1% | -$247.09 | 25 | 243 | FAIL |
| 7 | follow_move_big | 377 | 238/377 | -10.1% | -$190.86 | 14 | 133 | too early |
| 8 | follow_move_2 | 448 | 261/448 | -10.3% | -$231.65 | 14 | 214 | too early |
| 9 | sports_underdog | 4099 | 981/4099 | -11.6% | -$2367.79 | 23 | 16 | FAIL |
| 10 | follow_move_cheap | 252 | 78/252 | -15.1% | -$190.87 | 14 | 158 | too early |
| 11 | weather_forecast | 1352 | 705/1352 | -19.2% | -$1281.39 | 23 | 149 | FAIL |
| 12 | follow_move_crypto | 157 | 79/157 | -23.3% | -$182.55 | 13 | 48 | too early |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5594 | 2773/5594 | -4.5% | -$1252.69 | 25 | 191 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **sure_thing**: Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week**: Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move**: After a traded 10c+ move in a day, buy the side that went up.
- **fade_move**: After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_big**: follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2**: Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog**: Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **follow_move_cheap**: follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **weather_forecast**: Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto**: follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | sure_thing | safe_no_week | follow_move | fade_move | follow_move_big | follow_move_2 | sports_underdog | follow_move_cheap | weather_forecast | follow_move_crypto | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-11-30 |  |  | -$4.26 | +$3.57 | -$5.61 | -$20.51 | -$2.52 | -$5.61 | -$31.62 | +$15.19 | -$8.22 |  |  | -$17.75 |
| 2026-11-29 | -$3.35 | -$8.35 | -$60.47 | +$17.20 | -$38.65 | -$21.35 | -$6.76 | -$38.57 | -$214.85 | -$51.20 | -$81.88 | -$26.01 |  | -$21.49 |
| 2026-11-28 |  | -$5.00 | -$16.26 | +$14.66 | -$0.98 | -$90.78 | +$13.85 | -$0.98 | -$55.52 | -$16.18 | -$70.48 | +$4.46 |  | -$60.29 |
| 2026-11-27 | +$27.14 | +$22.14 | -$19.57 | -$12.19 | -$25.26 | -$33.01 | -$40.43 | +$3.17 | -$79.67 | -$43.18 | -$70.09 | -$20.34 |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 | -$40.62 | -$0.57 | -$15.99 | +$17.37 | -$13.20 | -$15.99 | -$106.69 | -$35.00 | -$37.54 | -$18.70 |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 | -$12.33 | -$15.90 | -$96.47 | +$107.49 | -$57.38 | -$91.89 | +$17.58 | -$28.35 | -$48.91 | -$16.25 |  | -$14.93 |
| 2026-11-24 | -$2.27 | -$13.69 | -$4.80 | -$6.58 | +$6.07 | -$37.61 | +$3.56 | +$7.51 | -$39.07 | -$20.06 | -$86.80 | +$4.91 |  | -$24.16 |
| 2026-11-23 | -$15.00 | -$25.00 | +$27.45 | +$2.47 | -$41.97 | -$110.21 | +$1.85 | -$47.22 | -$59.98 | -$19.72 | -$91.52 | -$38.17 |  | +$82.59 |
| 2026-11-22 | -$3.95 | -$3.95 | -$14.57 | +$9.81 | -$13.59 | +$42.30 | -$26.18 | -$3.52 | -$172.97 | -$13.94 | -$59.01 | -$8.55 |  | -$214.44 |
| 2026-11-21 | +$7.00 | +$7.00 | -$28.79 | -$3.69 | -$10.88 | +$37.86 | -$13.12 | +$11.35 | -$332.62 | +$19.46 | -$52.17 | -$8.79 |  | -$197.98 |

## Latest pretend buys (newest of each strategy first)

- 2026-11-30 move_ai_clean: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 US song this week? -> Yes at 0.192 ($5.00)
- 2026-11-30 move_ai: Will "All I Want For Christmas Is You - Mariah Carey" be the #1 US song this week? -> Yes at 0.192 ($5.00)
- 2026-11-30 sure_thing: Spread: Thunder (-23.5) -> Nets at 0.933 ($5.00)
- 2026-11-30 safe_no_week: Will Adama Barrow win the 2026 Gambian presidential election? -> Yes at 0.924 ($5.00)
- 2026-11-30 follow_move: Will the price of Solana be between $60 and $70 on December 4? -> No at 0.662 ($5.00)
- 2026-11-30 fade_move: Will the price of Solana be between $60 and $70 on December 4? -> Yes at 0.372 ($5.00)
- 2026-11-30 follow_move_big: Will the price of Solana be between $70 and $80 on December 2? -> Yes at 0.632 ($5.00)
- 2026-11-30 follow_move_2: Will there be 2 earthquakes of 6.5 or above magnitude worldwide? -> Yes at 0.352 ($5.00)
- 2026-11-30 sports_underdog: W15 Gurugram: Sameeksha Shroff vs Saumya Ronde -> Sameeksha Shroff at 0.194 ($5.00)
- 2026-11-30 follow_move_cheap: Will there be 2 earthquakes of 6.5 or above magnitude worldwide? -> Yes at 0.352 ($5.00)
- 2026-11-30 weather_forecast: Will the lowest temperature in Seattle be between 44-45°F on December 1? -> No at 0.666 ($5.00)
- 2026-11-30 follow_move_crypto: Will the price of Solana be between $60 and $70 on December 4? -> No at 0.662 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 2 checks, $0.26 of OpenAI credit (limit $1.00 a day). Since the start: 93 checks ($9.56 spent in all); on 60 the AI beat the price by 5c or more and 60 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 24 of the 93 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 54 with a result: AI error 0.265, market price 0.232 (lower is better; always saying 50% scores 0.250); the AI was closer on 19.
- Checks where it saw no betting odds, 38 with a result: AI error 0.237, market price 0.209 (lower is better; always saying 50% scores 0.250); the AI was closer on 14.
39 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 37 (0 with a problem).
18 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
