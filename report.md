# Polymarket strategy lab (pretend money)

Updated 2026-12-30 22:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | temp_observed_low | 4 | 3/4 | +1.7% | +$0.34 | 1 | 2 | too early |
| 2 | ladder_gap | 3 | 3/3 | +0.6% | +$0.11 | 3 | 0 | too early |
| 3 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 4 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | nothing to judge |
| 5 | coin_flip | 14382 | 7153/14382 | -3.2% | -$2288.00 | 55 | 223 | yardstick |

What each one does:

- **temp_observed_low**: Daily "Lowest temperature in <city>" markets, on the day itself: read the airport's own weather reports (the ones the market is settled on) and, at 4-7 am or 8 pm-midnight local time, buy Yes on the range holding the lowest reading so far, at 40-90c (past check: about +5-12c a share in November and again in December; strict pass rule).
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.
Strategies added from 30 Dec 2026 on (marked strict) must pass twice: first at less than 1 time in 1,000, because new ideas are now tried all the time and a few would clear 1 in 100 by luck; then again on fresh trades made after that, over another 14 days, at less than 1 in 100. Only then is it a PASS.

## Profit by day (trades that finished that day)

| Day | temp_observed_low | ladder_gap | price_gap | coin_flip |
|---|---|---|---|---|
| 2026-12-30 | +$0.34 |  |  | -$39.08 |
| 2026-12-29 |  |  |  | +$1.65 |
| 2026-12-28 |  |  |  | +$6.54 |
| 2026-12-27 |  |  |  | -$128.59 |
| 2026-12-26 |  |  |  | -$146.61 |
| 2026-12-25 |  |  |  | -$81.02 |
| 2026-12-24 |  |  |  | -$20.09 |
| 2026-12-23 |  |  |  | -$13.25 |
| 2026-12-22 |  |  |  | +$29.16 |
| 2026-12-21 |  |  |  | -$4.97 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-30 temp_observed_low: Will the lowest temperature in New York City be between 34°F and 35°F on December 30? -> Yes at 0.812 ($5.00)
- 2026-12-11 ladder_gap: No above 56,000 + every range above, BTC December 14 -> No 56,000 at 0.994 ($8.95)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-30 coin_flip: Will the highest temperature in Tel Aviv be 18°C on December 31? -> No at 0.272 ($5.00)
- 2026-12-30 temp_observed_low: Will the lowest temperature in Miami be between 58°F and 59°F on December 30? -> Yes at 0.432 ($5.00)
- 2026-12-07 ladder_gap: No above 64,000 + every range above, BTC December 10 -> No 64,000 at 0.994 ($4.97)
- 2026-12-30 coin_flip: Hyperliquid Up or Down - December 31, 4:15PM-4:20PM ET -> Up at 0.512 ($5.00)
- 2026-12-29 temp_observed_low: Will the lowest temperature in Seoul (Incheon) be -3°C on December 30? -> Yes at 0.871 ($5.00)
- 2026-12-03 ladder_gap: No above 68,000 + every range above, BTC December 5 -> No 68,000 at 0.994 ($4.97)
- 2026-12-30 coin_flip: Hyperliquid Up or Down - December 31, 3:30PM-3:35PM ET -> Up at 0.512 ($5.00)
- 2026-12-29 temp_observed_low: Will the lowest temperature in Miami be between 56°F and 57°F on December 29? -> Yes at 0.552 ($5.00)
- 2026-12-30 coin_flip: Will the highest temperature in Hong Kong be 22°C on December 31? -> No at 0.602 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 0 checks, $0.00 of OpenAI credit (limit $1.00 a day). Since the start: 352 checks ($34.03 spent in all); on 209 the AI beat the price by 5c or more and 202 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 96 of the 352 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 333 with a result: AI error 0.238, market price 0.184 (lower is better; always saying 50% scores 0.250); the AI was closer on 105.
- Checks where it saw no betting odds, 246 with a result: AI error 0.230, market price 0.185 (lower is better; always saying 50% scores 0.250); the AI was closer on 77.
19 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These failed their test (or could no longer pass it), so they make no new trades; a FAIL now stops a strategy by itself. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5943 | 5506/5943 | -1.1% | -$330.61 | 34 | 3 | FAIL |
| 2 | sports_favourite | 3160 | 2290/3160 | -1.3% | -$206.43 | 18 | 4 | FAIL |
| 3 | safe_no_week | 2541 | 2391/2541 | -1.7% | -$218.13 | 41 | 3 | FAIL |
| 4 | low_temp_favourite | 134 | 65/134 | -2.6% | -$17.37 | 13 | 6 | FAIL |
| 5 | fade_move | 1334 | 447/1334 | -6.2% | -$414.64 | 42 | 5 | FAIL |
| 6 | follow_move | 1196 | 710/1196 | -6.3% | -$375.87 | 41 | 5 | FAIL |
| 7 | nothing_happens_week | 79 | 56/79 | -6.6% | -$25.94 | 19 | 55 | FAIL |
| 8 | follow_move_big | 596 | 380/596 | -8.7% | -$258.58 | 26 | 1 | FAIL |
| 9 | crypto_model | 127 | 68/127 | -9.5% | -$58.53 | 22 | 0 | FAIL |
| 10 | follow_move_2 | 765 | 441/765 | -10.3% | -$391.84 | 30 | 2 | FAIL |
| 11 | sports_underdog | 4488 | 1083/4488 | -11.0% | -$2455.90 | 31 | 0 | FAIL |
| 12 | nothing_happens | 52 | 35/52 | -12.5% | -$32.40 | 15 | 1 | FAIL |
| 13 | move_ai_clean | 135 | 33/135 | -17.8% | -$118.64 | 40 | 7 | stopped early |
| 14 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 15 | move_ai | 192 | 50/192 | -20.7% | -$196.76 | 41 | 10 | FAIL |
| 16 | follow_move_crypto | 243 | 126/243 | -21.7% | -$263.69 | 21 | 0 | FAIL |
| 17 | follow_move_cheap | 465 | 131/465 | -23.2% | -$539.96 | 27 | 2 | FAIL |
| 18 | crypto_touch | 40 | 18/40 | -31.3% | -$61.33 | 14 | 0 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **sports_favourite** (stopped 2026-12-16): Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **low_temp_favourite** (stopped 2026-12-30): Daily "Lowest temperature in <city>" markets, the day before (22-40 hours before the end): buy Yes on the range the market rates most likely, at 40-90c (past check: about +25-31% per $1 over ~125 buys).
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **nothing_happens_week** (stopped 2026-12-29): nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **crypto_model** (stopped 2026-12-16): Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **nothing_happens** (stopped 2026-12-16): Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **move_ai_clean** (stopped 2026-12-29): Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **move_ai** (stopped 2026-12-29): After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **crypto_touch** (stopped 2026-12-16): Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 37 (37 with a problem).
Latest problem: 8 position(s) ended more than 30 days ago and Polymarket has still not settled their market
17 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
