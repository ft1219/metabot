# Polymarket strategy lab (pretend money)

Updated 2027-01-01 22:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | temp_observed_low | 10 | 8/10 | +18.5% | +$9.25 | 3 | 5 | too early |
| 2 | ladder_gap | 3 | 3/3 | +0.6% | +$0.11 | 3 | 0 | too early |
| 3 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 4 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | nothing to judge |
| 5 | coin_flip | 14865 | 7392/14865 | -3.2% | -$2379.33 | 57 | 323 | yardstick |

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
| 2027-01-01 | +$5.38 |  |  | -$14.56 |
| 2026-12-31 | +$3.53 |  |  | -$53.65 |
| 2026-12-30 | +$0.34 |  |  | -$62.19 |
| 2026-12-29 |  |  |  | +$1.65 |
| 2026-12-28 |  |  |  | +$6.54 |
| 2026-12-27 |  |  |  | -$128.59 |
| 2026-12-26 |  |  |  | -$146.61 |
| 2026-12-25 |  |  |  | -$81.02 |
| 2026-12-24 |  |  |  | -$20.09 |
| 2026-12-23 |  |  |  | -$13.25 |

## Latest pretend buys (newest of each strategy first)

- 2027-01-01 temp_observed_low: Will the lowest temperature in London be 3°C on January 1? -> Yes at 0.492 ($5.00)
- 2026-12-11 ladder_gap: No above 56,000 + every range above, BTC December 14 -> No 56,000 at 0.994 ($8.95)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2027-01-01 coin_flip: Ethereum Up or Down - January 2, 4:15PM-4:30PM ET -> Down at 0.512 ($5.00)
- 2027-01-01 temp_observed_low: Will the lowest temperature in Chengdu be 4°C on January 2? -> Yes at 0.522 ($5.00)
- 2026-12-07 ladder_gap: No above 64,000 + every range above, BTC December 10 -> No 64,000 at 0.994 ($4.97)
- 2027-01-01 coin_flip: Hyperliquid Up or Down - January 1, 11:30PM-11:45PM ET -> Down at 0.527 ($5.00)
- 2027-01-01 temp_observed_low: Will the lowest temperature in Seoul (Incheon) be -8°C on January 2? -> Yes at 0.762 ($5.00)
- 2026-12-03 ladder_gap: No above 68,000 + every range above, BTC December 5 -> No 68,000 at 0.994 ($4.97)
- 2027-01-01 coin_flip: Georgia State Panthers vs. Louisiana-Lafayette Ragin' Cajuns (W) -> Georgia State Panthers at 0.321 ($5.00)
- 2027-01-01 temp_observed_low: Will the lowest temperature in Moscow be 0°C on January 1? -> Yes at 0.812 ($5.00)
- 2027-01-01 coin_flip: Maccabi Haifa FC vs. Hapoel Ironi Kiryat Shmona FC: Both Teams to Score -> No at 0.472 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 0 checks, $0.00 of OpenAI credit (limit $1.00 a day). Since the start: 352 checks ($34.03 spent in all); on 209 the AI beat the price by 5c or more and 202 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 96 of the 352 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 348 with a result: AI error 0.242, market price 0.181 (lower is better; always saying 50% scores 0.250); the AI was closer on 107.
- Checks where it saw no betting odds, 255 with a result: AI error 0.234, market price 0.182 (lower is better; always saying 50% scores 0.250); the AI was closer on 78.
4 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These failed their test (or could no longer pass it), so they make no new trades; a FAIL now stops a strategy by itself. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5943 | 5506/5943 | -1.1% | -$330.61 | 34 | 3 | FAIL |
| 2 | sports_favourite | 3160 | 2290/3160 | -1.3% | -$206.43 | 18 | 4 | FAIL |
| 3 | safe_no_week | 2541 | 2391/2541 | -1.7% | -$218.13 | 41 | 3 | FAIL |
| 4 | low_temp_favourite | 139 | 68/139 | -2.1% | -$14.28 | 14 | 1 | FAIL |
| 5 | nothing_happens_week | 106 | 81/106 | -3.1% | -$16.26 | 21 | 28 | FAIL |
| 6 | fade_move | 1335 | 448/1335 | -6.2% | -$412.90 | 43 | 4 | FAIL |
| 7 | follow_move | 1197 | 710/1197 | -6.4% | -$380.87 | 42 | 4 | FAIL |
| 8 | follow_move_big | 596 | 380/596 | -8.7% | -$258.58 | 26 | 1 | FAIL |
| 9 | crypto_model | 127 | 68/127 | -9.5% | -$58.53 | 22 | 0 | FAIL |
| 10 | follow_move_2 | 766 | 441/766 | -10.4% | -$396.84 | 31 | 1 | FAIL |
| 11 | sports_underdog | 4488 | 1083/4488 | -11.0% | -$2455.90 | 31 | 0 | FAIL |
| 12 | nothing_happens | 52 | 35/52 | -12.5% | -$32.40 | 15 | 1 | FAIL |
| 13 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 14 | follow_move_crypto | 243 | 126/243 | -21.7% | -$263.69 | 21 | 0 | FAIL |
| 15 | move_ai_clean | 142 | 33/142 | -21.9% | -$153.64 | 42 | 0 | stopped early |
| 16 | follow_move_cheap | 466 | 131/466 | -23.4% | -$544.96 | 28 | 1 | FAIL |
| 17 | move_ai | 202 | 50/202 | -24.7% | -$246.76 | 43 | 0 | FAIL |
| 18 | crypto_touch | 40 | 18/40 | -31.3% | -$61.33 | 14 | 0 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **sports_favourite** (stopped 2026-12-16): Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **low_temp_favourite** (stopped 2026-12-30): Daily "Lowest temperature in <city>" markets, the day before (22-40 hours before the end): buy Yes on the range the market rates most likely, at 40-90c (past check: about +25-31% per $1 over ~125 buys).
- **nothing_happens_week** (stopped 2026-12-29): nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **crypto_model** (stopped 2026-12-16): Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **nothing_happens** (stopped 2026-12-16): Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **move_ai_clean** (stopped 2026-12-29): Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **move_ai** (stopped 2026-12-29): After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **crypto_touch** (stopped 2026-12-16): Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 37 (37 with a problem).
Latest problem: 14 position(s) ended more than 30 days ago and Polymarket has still not settled their market
9 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
