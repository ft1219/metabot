# Polymarket strategy lab (pretend money)

Updated 2026-12-01 03:27 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 45 | 14/45 | +15.9% | +$35.19 | 12 | 19 | too early |
| 2 | move_ai_clean | 33 | 10/33 | +9.0% | +$14.39 | 11 | 14 | too early |
| 3 | sure_thing | 5462 | 5062/5462 | -1.1% | -$294.68 | 25 | 197 | FAIL |
| 4 | safe_no_week | 2032 | 1915/2032 | -1.6% | -$157.79 | 26 | 407 | FAIL |
| 5 | follow_move | 974 | 581/974 | -6.5% | -$317.13 | 26 | 175 | FAIL |
| 6 | fade_move | 1080 | 358/1080 | -7.8% | -$422.82 | 26 | 196 | FAIL |
| 7 | follow_move_big | 437 | 279/437 | -8.9% | -$195.08 | 15 | 114 | FAIL |
| 8 | sports_underdog | 4221 | 1017/4221 | -11.0% | -$2318.67 | 24 | 32 | FAIL |
| 9 | follow_move_2 | 543 | 312/543 | -12.3% | -$333.30 | 15 | 172 | FAIL |
| 10 | weather_forecast | 1417 | 738/1417 | -19.2% | -$1338.80 | 24 | 153 | FAIL |
| 11 | follow_move_crypto | 171 | 87/171 | -22.9% | -$195.85 | 14 | 50 | FAIL |
| 12 | follow_move_cheap | 315 | 88/315 | -23.7% | -$373.63 | 15 | 133 | FAIL |
| 13 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 14 | coin_flip | 5827 | 2897/5827 | -4.2% | -$1221.44 | 26 | 238 | yardstick |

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
| 2026-12-01 | -$7.96 | -$7.96 | +$0.44 | -$6.43 | -$3.97 | -$31.71 | +$12.90 | -$31.05 | -$3.53 | -$4.39 |  | -$2.30 |  | +$40.39 |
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
- 2026-12-01 sure_thing: Solana Up or Down on December 1? -> Up at 0.950 ($5.00)
- 2026-12-01 safe_no_week: Will the highest temperature in Austin be between 72-73°F on December 2? -> No at 0.984 ($5.00)
- 2026-11-30 follow_move: XRP Up or Down on December 1? -> Up at 0.612 ($5.00)
- 2026-12-01 fade_move: Will South Korea ETF (EWY) hit (LOW) $134 Week of November 30 2026? -> Yes at 0.200 ($5.00)
- 2026-12-01 follow_move_big: XRP Up or Down on December 1? -> Up at 0.722 ($5.00)
- 2026-12-01 sports_underdog: Valorant: VARREL vs Dplus (BO3) - VCT Pacific Kickoff: Korea Closed Qualifier Playoffs -> Dplus at 0.341 ($5.00)
- 2026-11-30 follow_move_2: XRP Up or Down on December 1? -> Up at 0.612 ($5.00)
- 2026-12-01 weather_forecast: Will the highest temperature in Madrid be 11°C on December 2? -> No at 0.682 ($5.00)
- 2026-11-30 follow_move_crypto: XRP Up or Down on December 1? -> Up at 0.612 ($5.00)
- 2026-12-01 follow_move_cheap: Will 1500+ ships transit the Malacca Strait week of November 30? -> No at 0.463 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 2 checks, $0.19 of OpenAI credit (limit $1.00 a day). Since the start: 102 checks ($10.39 spent in all); on 64 the AI beat the price by 5c or more and 64 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 27 of the 102 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 67 with a result: AI error 0.234, market price 0.208 (lower is better; always saying 50% scores 0.250); the AI was closer on 23.
- Checks where it saw no betting odds, 47 with a result: AI error 0.207, market price 0.180 (lower is better; always saying 50% scores 0.250); the AI was closer on 16.
35 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
18 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
