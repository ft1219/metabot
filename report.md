# Polymarket strategy lab (pretend money)

Updated 2026-12-04 04:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 58 | 18/58 | +3.9% | +$11.18 | 14 | 13 | too early |
| 2 | crypto_model | 11 | 8/11 | -2.8% | -$1.56 | 2 | 23 | too early |
| 3 | move_ai_clean | 42 | 12/42 | -3.8% | -$7.74 | 13 | 10 | too early |
| 4 | sports_favourite | 421 | 296/421 | -5.1% | -$106.56 | 3 | 67 | too early |
| 5 | nothing_happens | 3 | 2/3 | -6.4% | -$0.96 | 2 | 2 | too early |
| 6 | crypto_touch | 2 | 0/2 | -100.0% | -$10.00 | 1 | 2 | too early |
| 7 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 8 | nothing_happens_week | 0 | - | - | +$0.00 | 0 | 17 | too early |
| 9 | ladder_gap | 0 | - | - | +$0.00 | 0 | 1 | too early |
| 10 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 11 | coin_flip | 6630 | 3292/6630 | -4.1% | -$1356.73 | 29 | 304 | yardstick |

What each one does:

- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **crypto_touch**: Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai | crypto_model | move_ai_clean | sports_favourite | nothing_happens | crypto_touch | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|
| 2026-12-04 |  |  |  | -$2.76 | -$5.00 |  |  | -$3.71 |
| 2026-12-03 | -$5.00 | -$9.46 | -$5.00 | -$59.07 | +$4.04 | -$10.00 |  | +$12.35 |
| 2026-12-02 | -$8.29 | +$7.90 | -$3.29 | -$44.73 |  |  |  | -$88.75 |
| 2026-12-01 | -$18.68 |  | -$21.80 |  |  |  |  | -$14.77 |
| 2026-11-30 | -$10.93 |  | -$26.11 |  |  |  |  | -$26.88 |
| 2026-11-29 | -$8.35 |  | -$3.35 |  |  |  |  | -$21.49 |
| 2026-11-28 | -$5.00 |  |  |  |  |  |  | -$60.29 |
| 2026-11-27 | +$22.14 |  | +$27.14 |  |  |  |  | -$42.01 |
| 2026-11-26 | -$15.00 |  | -$15.00 |  |  |  |  | -$41.54 |
| 2026-11-25 | +$34.67 |  | +$34.67 |  |  |  |  | -$14.93 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-04 move_ai: Will the price of XRP be between $0.80 and $0.90 on December 7? -> No at 0.492 ($5.00)
- 2026-12-04 crypto_model: Will the price of Bitcoin be above $54,000 on December 7? -> No at 0.650 ($5.00)
- 2026-12-04 move_ai_clean: Will the price of XRP be between $0.80 and $0.90 on December 7? -> No at 0.492 ($5.00)
- 2026-12-04 sports_favourite: Counter-Strike: Team Falcons vs NIP (BO3) - PGL Major Singapore Stage 3 -> Team Falcons at 0.691 ($5.00)
- 2026-12-03 nothing_happens: Will Trump say "Safe" or "Safest" during the National Christmas Tree Lighting? -> No at 0.642 ($5.00)
- 2026-12-03 crypto_touch: Will Solana dip to $60 on December 3? -> No at 0.584 ($5.00)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-03 nothing_happens_week: Will 320+ ships transit the Suez Canal week of November 30? -> No at 0.792 ($5.00)
- 2026-12-03 ladder_gap: No above 68,000 + every range above, BTC December 5 -> No 68,000 at 0.994 ($4.97)
- 2026-12-04 coin_flip: UFC Fight Night: Levan Chokheli vs. Islam Dulatov (Welterweight, Main Card) -> Levan Chokheli at 0.432 ($5.00)
- 2026-12-04 move_ai: Will the price of Bitcoin be less than $50,000 on December 5? -> Yes at 0.214 ($5.00)
- 2026-12-03 crypto_model: Will the price of Bitcoin be between $50,000 and $52,000 on December 5? -> Yes at 0.169 ($1.86)

## AI check (move_ai, move_ai_clean)

Today: 3 checks, $0.22 of OpenAI credit (limit $1.00 a day). Since the start: 130 checks ($12.88 spent in all); on 72 the AI beat the price by 5c or more and 71 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 32 of the 130 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 97 with a result: AI error 0.265, market price 0.200 (lower is better; always saying 50% scores 0.250); the AI was closer on 33.
- Checks where it saw no betting odds, 69 with a result: AI error 0.262, market price 0.190 (lower is better; always saying 50% scores 0.250); the AI was closer on 24.
33 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5925 | 5489/5925 | -1.1% | -$330.37 | 28 | 21 | FAIL |
| 2 | safe_no_week | 2356 | 2227/2356 | -1.3% | -$147.93 | 29 | 188 | FAIL |
| 3 | follow_move | 1087 | 655/1087 | -5.5% | -$298.05 | 29 | 114 | FAIL |
| 4 | follow_move_big | 534 | 348/534 | -6.6% | -$176.94 | 17 | 63 | FAIL |
| 5 | follow_move_2 | 656 | 386/656 | -9.6% | -$314.02 | 18 | 111 | FAIL |
| 6 | fade_move | 1207 | 394/1207 | -9.6% | -$578.68 | 29 | 132 | FAIL |
| 7 | sports_underdog | 4482 | 1081/4482 | -11.0% | -$2443.94 | 26 | 6 | FAIL |
| 8 | follow_move_crypto | 211 | 115/211 | -17.1% | -$180.75 | 17 | 32 | FAIL |
| 9 | weather_forecast | 1617 | 848/1617 | -18.9% | -$1504.76 | 27 | 13 | FAIL |
| 10 | follow_move_cheap | 389 | 109/389 | -24.5% | -$476.95 | 18 | 78 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 37 (0 with a problem).
128 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
