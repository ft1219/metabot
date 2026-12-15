# Polymarket strategy lab (pretend money)

Updated 2026-12-15 22:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 84 | 26/84 | +8.0% | +$33.09 | 25 | 8 | too early |
| 2 | move_ai | 118 | 39/118 | +5.7% | +$33.09 | 26 | 12 | too early |
| 3 | sports_favourite | 2832 | 2039/2832 | -2.0% | -$278.06 | 14 | 60 | too early |
| 4 | nothing_happens_week | 34 | 24/34 | -12.2% | -$20.75 | 7 | 19 | too early |
| 5 | nothing_happens | 44 | 29/44 | -14.5% | -$31.87 | 11 | 7 | too early |
| 6 | crypto_model | 89 | 44/89 | -17.9% | -$76.99 | 14 | 14 | too early |
| 7 | crypto_touch | 36 | 14/36 | -38.3% | -$67.24 | 12 | 1 | too early |
| 8 | ladder_gap | 3 | 3/3 | +0.6% | +$0.11 | 3 | 0 | too early |
| 9 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 10 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 11 | coin_flip | 10086 | 5030/10086 | -3.0% | -$1521.25 | 40 | 225 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **crypto_touch**: Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | sports_favourite | nothing_happens_week | nothing_happens | crypto_model | crypto_touch | ladder_gap | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-15 | +$4.61 | +$19.54 | +$12.23 | -$17.78 | -$5.53 | +$28.61 | -$10.00 |  |  | -$84.15 |
| 2026-12-14 | -$5.01 | -$5.01 | -$21.01 | -$3.76 | +$0.87 | -$35.00 | +$6.91 | +$0.05 |  | +$147.28 |
| 2026-12-13 | +$17.54 | +$17.54 | -$70.18 | +$0.68 | +$0.55 | -$25.62 | -$20.00 |  |  | -$107.35 |
| 2026-12-12 | -$14.61 | -$19.61 | +$30.89 | -$3.45 | -$5.00 | -$30.24 | -$15.87 |  |  | -$42.75 |
| 2026-12-11 | -$25.00 | -$30.00 | -$56.83 | +$1.40 | +$2.22 | +$10.94 | -$3.27 |  |  | -$21.60 |
| 2026-12-10 | -$5.00 | -$8.52 | -$19.70 |  |  | +$10.03 | -$2.58 | +$0.03 |  | -$81.31 |
| 2026-12-09 | -$5.00 | +$0.15 | -$8.74 |  | +$1.56 | -$15.24 | -$3.78 |  |  | +$29.53 |
| 2026-12-08 | -$12.71 | -$18.18 | -$61.19 | -$10.02 | -$10.47 | -$2.17 | +$5.16 |  |  | +$53.95 |
| 2026-12-07 | +$9.85 | +$9.85 | -$60.53 | +$12.20 | -$13.42 | -$7.80 | +$2.48 |  |  | +$34.14 |
| 2026-12-06 | +$52.17 | +$52.17 | +$52.92 |  |  | +$0.76 |  |  |  | -$30.80 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-15 move_ai_clean: Will Trump's approval rating be between 37.5 and 37.9 on December 18, 2026? -> No at 0.655 ($5.00)
- 2026-12-15 move_ai: Will "Dune: Part Three" Opening Weekend Box Office be between 70m and 90m? -> No at 0.502 ($5.00)
- 2026-12-15 sports_favourite: Spread: Texas Tech Red Raiders (-38.5) -> Incarnate Word Cardinals at 0.632 ($5.00)
- 2026-12-15 nothing_happens_week: Will Trump's approval rating be at least 38.0 on December 18, 2026? -> No at 0.612 ($5.00)
- 2026-12-15 nothing_happens: Will Howard Lutnick say "Trump" 10+ times during his Senate hearing? -> No at 0.602 ($5.00)
- 2026-12-15 crypto_model: Will the price of Ethereum be between $1,400 and $1,500 on December 21? -> No at 0.652 ($5.00)
- 2026-12-15 crypto_touch: Will Ethereum reach $1,400 on December 15? -> No at 0.482 ($5.00)
- 2026-12-11 ladder_gap: No above 56,000 + every range above, BTC December 14 -> No 56,000 at 0.994 ($8.95)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-15 coin_flip: Zcash Up or Down - December 15, 8:05PM-8:10PM ET -> Down at 0.512 ($5.00)
- 2026-12-15 move_ai_clean: Will the price of Solana be between $50 and $60 on December 16? -> No at 0.111 ($5.00)
- 2026-12-15 move_ai: Will UK annual inflation be between 3.7% and 3.8% in November? -> No at 0.492 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 9 checks, $0.85 of OpenAI credit (limit $1.00 a day). Since the start: 231 checks ($22.76 spent in all); on 132 the AI beat the price by 5c or more and 130 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 63 of the 231 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 208 with a result: AI error 0.235, market price 0.196 (lower is better; always saying 50% scores 0.250); the AI was closer on 75.
- Checks where it saw no betting odds, 152 with a result: AI error 0.226, market price 0.191 (lower is better; always saying 50% scores 0.250); the AI was closer on 54.
23 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5942 | 5505/5942 | -1.1% | -$330.86 | 33 | 4 | FAIL |
| 2 | safe_no_week | 2538 | 2388/2538 | -1.7% | -$218.88 | 38 | 6 | FAIL |
| 3 | fade_move | 1327 | 445/1327 | -6.2% | -$411.37 | 38 | 12 | FAIL |
| 4 | follow_move | 1189 | 705/1189 | -6.4% | -$379.85 | 37 | 12 | FAIL |
| 5 | follow_move_big | 595 | 379/595 | -8.7% | -$259.42 | 25 | 2 | FAIL |
| 6 | follow_move_2 | 758 | 436/758 | -10.5% | -$395.82 | 26 | 9 | FAIL |
| 7 | sports_underdog | 4487 | 1082/4487 | -11.0% | -$2457.82 | 30 | 1 | FAIL |
| 8 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 9 | follow_move_crypto | 243 | 126/243 | -21.7% | -$263.69 | 21 | 0 | FAIL |
| 10 | follow_move_cheap | 462 | 130/462 | -23.2% | -$535.54 | 25 | 5 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).

## Price gaps seen today

2 near-gaps recorded (full sets within a few cents of their payout). Cheapest: "Avengers: Doomsday" Opening Weekend Box Office (yes), 1.004 for a $1 payout.

Runs in the last 24 hours: 37 (37 with a problem).
Latest problem: 6 position(s) ended more than 30 days ago and Polymarket has still not settled their market
48 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
