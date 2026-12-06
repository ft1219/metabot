# Polymarket strategy lab (pretend money)

Updated 2026-12-06 18:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 53 | 19/53 | +26.4% | +$68.41 | 16 | 9 | too early |
| 2 | move_ai | 73 | 25/73 | +18.8% | +$67.33 | 17 | 12 | too early |
| 3 | sports_favourite | 1027 | 752/1027 | -0.7% | -$34.54 | 5 | 87 | too early |
| 4 | crypto_model | 34 | 22/34 | -6.4% | -$10.51 | 5 | 12 | too early |
| 5 | crypto_touch | 9 | 2/9 | -58.4% | -$26.29 | 3 | 2 | too early |
| 6 | nothing_happens | 5 | 3/5 | -10.6% | -$2.66 | 3 | 23 | too early |
| 7 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 8 | ladder_gap | 1 | 1/1 | +0.6% | +$0.03 | 1 | 0 | too early |
| 9 | nothing_happens_week | 0 | - | - | +$0.00 | 0 | 25 | too early |
| 10 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 11 | coin_flip | 7414 | 3680/7414 | -3.8% | -$1391.74 | 31 | 270 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **crypto_touch**: Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | sports_favourite | crypto_model | crypto_touch | nothing_happens | price_gap | ladder_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-06 | +$52.17 | +$52.17 | +$41.38 | +$0.76 |  |  |  |  | +$26.44 |
| 2026-12-05 | +$19.97 | +$9.97 | +$37.85 | -$24.95 | -$10.00 | -$5.00 |  | +$0.03 | -$46.26 |
| 2026-12-04 | +$4.01 | -$5.99 | -$9.97 | +$15.24 | -$6.29 | -$1.70 |  |  | -$18.90 |
| 2026-12-03 | -$5.00 | -$5.00 | -$59.07 | -$9.46 | -$10.00 | +$4.04 |  |  | +$12.35 |
| 2026-12-02 | -$3.29 | -$8.29 | -$44.73 | +$7.90 |  |  |  |  | -$88.75 |
| 2026-12-01 | -$21.80 | -$18.68 |  |  |  |  |  |  | -$14.77 |
| 2026-11-30 | -$26.11 | -$10.93 |  |  |  |  |  |  | -$26.88 |
| 2026-11-29 | -$3.35 | -$8.35 |  |  |  |  |  |  | -$21.49 |
| 2026-11-28 |  | -$5.00 |  |  |  |  |  |  | -$60.29 |
| 2026-11-27 | +$27.14 | +$22.14 |  |  |  |  |  |  | -$42.01 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-06 move_ai_clean: Will Silver (XAGUSD) hit (HIGH) $52 Week of December 7 2026? -> Yes at 0.115 ($4.61)
- 2026-12-06 move_ai: Will Silver (XAGUSD) hit (HIGH) $52 Week of December 7 2026? -> Yes at 0.115 ($4.61)
- 2026-12-06 sports_favourite: Call of Duty: Cloud9 New York vs M80 Boston (BO5) - Call of Duty League Kickoff Classic Group B -> Cloud9 New York at 0.642 ($5.00)
- 2026-12-06 crypto_model: Will the price of Ethereum be between $1,300 and $1,400 on December 8? -> Yes at 0.265 ($5.00)
- 2026-12-06 crypto_touch: Will Ethereum dip to $1,250 on December 6? -> No at 0.901 ($5.00)
- 2026-12-06 nothing_happens: Will Emma D’Arcy be nominated for Best Actress – Television Drama at the 84th Golden Globes? -> No at 0.831 ($5.00)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-03 ladder_gap: No above 68,000 + every range above, BTC December 5 -> No 68,000 at 0.994 ($4.97)
- 2026-12-06 nothing_happens_week: NASA shutdown by December 12? -> No at 0.881 ($5.00)
- 2026-12-06 coin_flip: CF Universidad de Chile vs. CD Unión La Calera: CD Unión La Calera O/U 1.5 -> Over at 0.412 ($4.12)
- 2026-12-06 move_ai_clean: Will the price of Ethereum be between $1,300 and $1,400 on December 7? -> No at 0.622 ($5.00)
- 2026-12-06 move_ai: Will the price of Ethereum be between $1,300 and $1,400 on December 7? -> No at 0.622 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 7 checks, $0.73 of OpenAI credit (limit $1.00 a day). Since the start: 152 checks ($15.11 spent in all); on 86 the AI beat the price by 5c or more and 85 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 41 of the 152 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 127 with a result: AI error 0.266, market price 0.213 (lower is better; always saying 50% scores 0.250); the AI was closer on 48.
- Checks where it saw no betting odds, 93 with a result: AI error 0.250, market price 0.205 (lower is better; always saying 50% scores 0.250); the AI was closer on 39.
25 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5928 | 5492/5928 | -1.1% | -$329.75 | 28 | 18 | FAIL |
| 2 | safe_no_week | 2451 | 2310/2451 | -1.5% | -$189.28 | 31 | 93 | FAIL |
| 3 | follow_move | 1146 | 684/1146 | -5.9% | -$338.14 | 31 | 55 | FAIL |
| 4 | fade_move | 1270 | 424/1270 | -7.4% | -$466.42 | 31 | 69 | FAIL |
| 5 | follow_move_big | 574 | 367/574 | -8.5% | -$244.27 | 20 | 23 | FAIL |
| 6 | follow_move_2 | 715 | 415/715 | -9.9% | -$354.10 | 20 | 52 | FAIL |
| 7 | sports_underdog | 4485 | 1082/4485 | -11.0% | -$2447.82 | 28 | 3 | FAIL |
| 8 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 9 | follow_move_crypto | 235 | 123/235 | -20.7% | -$242.92 | 20 | 8 | FAIL |
| 10 | follow_move_cheap | 431 | 124/431 | -22.3% | -$481.09 | 20 | 36 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
181 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
