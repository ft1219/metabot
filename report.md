# Polymarket strategy lab (pretend money)

Updated 2026-12-25 16:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | low_temp_favourite | 77 | 40/77 | +3.7% | +$14.21 | 8 | 17 | too early |
| 2 | nothing_happens_week | 59 | 44/59 | -3.1% | -$9.10 | 14 | 44 | FAIL |
| 3 | move_ai_clean | 121 | 30/121 | -13.2% | -$78.48 | 34 | 11 | too early |
| 4 | move_ai | 168 | 46/168 | -13.9% | -$115.04 | 36 | 15 | FAIL |
| 5 | ladder_gap | 3 | 3/3 | +0.6% | +$0.11 | 3 | 0 | too early |
| 6 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 7 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 8 | coin_flip | 12803 | 6376/12803 | -3.1% | -$1980.31 | 50 | 290 | yardstick |

What each one does:

- **low_temp_favourite**: Daily "Lowest temperature in <city>" markets, the day before (22-40 hours before the end): buy Yes on the range the market rates most likely, at 40-90c (past check: about +25-31% per $1 over ~125 buys).
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | low_temp_favourite | nothing_happens_week | move_ai_clean | move_ai | ladder_gap | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|
| 2026-12-25 | -$11.41 | +$1.32 |  | -$3.84 |  |  | -$79.42 |
| 2026-12-24 | -$2.63 |  | -$25.00 | -$30.00 |  |  | -$20.09 |
| 2026-12-23 | -$3.37 |  | -$10.00 | -$10.00 |  |  | -$13.25 |
| 2026-12-22 | +$4.20 | -$4.98 | +$1.31 | -$11.57 |  |  | +$29.16 |
| 2026-12-21 | +$14.00 | +$8.69 | -$7.45 | -$12.45 |  |  | -$4.97 |
| 2026-12-20 | +$0.30 |  | -$25.00 | -$25.00 |  |  | -$133.68 |
| 2026-12-19 | +$18.49 | +$1.05 | -$15.00 | -$15.00 |  |  | -$177.77 |
| 2026-12-18 | -$5.37 | +$1.01 | -$15.00 | -$20.00 |  |  | -$13.29 |
| 2026-12-17 |  | -$0.01 | -$5.43 | -$10.43 |  |  | +$127.31 |
| 2026-12-16 |  | +$4.57 | -$10.00 | -$9.85 |  |  | -$153.82 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-24 low_temp_favourite: Will the lowest temperature in New York City be between 36°F and 37°F on December 26? -> Yes at 0.468 ($5.00)
- 2026-12-25 nothing_happens_week: DeSantis's Republican nomination odds dip to 10% by December 31? -> No at 0.901 ($5.00)
- 2026-12-25 move_ai_clean: Will the price of Bitcoin be above $48,000 on December 27? -> No at 0.181 ($5.00)
- 2026-12-25 move_ai: Will the price of Bitcoin be above $48,000 on December 27? -> No at 0.181 ($5.00)
- 2026-12-11 ladder_gap: No above 56,000 + every range above, BTC December 14 -> No 56,000 at 0.994 ($8.95)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-25 coin_flip: Counter-Strike: KOMANDA vs Esport Academy Copenhagen (BO3) - United21 Playoffs -> Esport Academy Copenhagen at 0.492 ($5.00)
- 2026-12-24 low_temp_favourite: Will the lowest temperature in Seoul (Incheon) be -10°C on December 26? -> Yes at 0.482 ($5.00)
- 2026-12-25 nothing_happens_week: Russian missile or drone impact in an EU country by December 31, 2026? -> No at 0.900 ($5.00)
- 2026-12-25 move_ai_clean: Will the price of Ethereum be between $1,400 and $1,500 on December 29? -> Yes at 0.101 ($5.00)
- 2026-12-25 move_ai: Will the price of Ethereum be between $1,400 and $1,500 on December 29? -> Yes at 0.101 ($5.00)
- 2026-12-07 ladder_gap: No above 64,000 + every range above, BTC December 10 -> No 64,000 at 0.994 ($4.97)

## AI check (move_ai, move_ai_clean)

Today: 8 checks, $0.61 of OpenAI credit (limit $1.00 a day). Since the start: 321 checks ($30.86 spent in all); on 189 the AI beat the price by 5c or more and 183 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 81 of the 321 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 286 with a result: AI error 0.240, market price 0.191 (lower is better; always saying 50% scores 0.250); the AI was closer on 94.
- Checks where it saw no betting odds, 212 with a result: AI error 0.237, market price 0.191 (lower is better; always saying 50% scores 0.250); the AI was closer on 69.
35 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5943 | 5506/5943 | -1.1% | -$330.61 | 34 | 3 | FAIL |
| 2 | sports_favourite | 3160 | 2290/3160 | -1.3% | -$206.43 | 18 | 4 | FAIL |
| 3 | safe_no_week | 2540 | 2390/2540 | -1.7% | -$218.50 | 40 | 4 | FAIL |
| 4 | follow_move | 1194 | 709/1194 | -6.2% | -$372.22 | 40 | 7 | FAIL |
| 5 | fade_move | 1332 | 446/1332 | -6.3% | -$419.25 | 41 | 7 | FAIL |
| 6 | follow_move_big | 596 | 380/596 | -8.7% | -$258.58 | 26 | 1 | FAIL |
| 7 | crypto_model | 127 | 68/127 | -9.5% | -$58.53 | 22 | 0 | FAIL |
| 8 | follow_move_2 | 763 | 440/763 | -10.2% | -$388.19 | 29 | 4 | FAIL |
| 9 | sports_underdog | 4488 | 1083/4488 | -11.0% | -$2455.90 | 31 | 0 | FAIL |
| 10 | nothing_happens | 52 | 35/52 | -12.5% | -$32.40 | 15 | 1 | FAIL |
| 11 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 12 | follow_move_crypto | 243 | 126/243 | -21.7% | -$263.69 | 21 | 0 | FAIL |
| 13 | follow_move_cheap | 465 | 131/465 | -23.2% | -$539.96 | 27 | 2 | FAIL |
| 14 | crypto_touch | 40 | 18/40 | -31.3% | -$61.33 | 14 | 0 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **sports_favourite** (stopped 2026-12-16): Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **crypto_model** (stopped 2026-12-16): Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **nothing_happens** (stopped 2026-12-16): Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).
- **crypto_touch** (stopped 2026-12-16): Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.

## Price gaps seen today

1 near-gaps recorded (full sets within a few cents of their payout). Cheapest: GPU rental prices (B200) end of 2026? (no), 9.169 for a $9 payout.

Runs in the last 24 hours: 36 (36 with a problem).
Latest problem: 6 position(s) ended more than 30 days ago and Polymarket has still not settled their market
24 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
