# Polymarket strategy lab (pretend money)

Updated 2026-12-03 14:47 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 57 | 18/57 | +5.8% | +$16.18 | 13 | 11 | too early |
| 2 | move_ai_clean | 41 | 12/41 | -1.4% | -$2.74 | 12 | 8 | too early |
| 3 | sports_favourite | 270 | 191/270 | -4.7% | -$63.96 | 2 | 89 | too early |
| 4 | crypto_model | 3 | 3/3 | +52.7% | +$7.90 | 1 | 30 | too early |
| 5 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 6 | nothing_happens | 1 | 1/1 | +40.4% | +$2.02 | 1 | 4 | too early |
| 7 | crypto_touch | 1 | 0/1 | -100.0% | -$5.00 | 1 | 3 | too early |
| 8 | nothing_happens_week | 0 | - | - | +$0.00 | 0 | 17 | too early |
| 9 | ladder_gap | 0 | - | - | +$0.00 | 0 | 1 | too early |
| 10 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 11 | coin_flip | 6484 | 3218/6484 | -4.2% | -$1364.29 | 28 | 290 | yardstick |

What each one does:

- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **crypto_touch**: Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai | move_ai_clean | sports_favourite | crypto_model | price_gap | nothing_happens | crypto_touch | coin_flip |
|---|---|---|---|---|---|---|---|---|
| 2026-12-03 |  |  | -$19.23 |  |  | +$2.02 | -$5.00 | +$1.06 |
| 2026-12-02 | -$8.29 | -$3.29 | -$44.73 | +$7.90 |  |  |  | -$88.75 |
| 2026-12-01 | -$18.68 | -$21.80 |  |  |  |  |  | -$14.77 |
| 2026-11-30 | -$10.93 | -$26.11 |  |  |  |  |  | -$26.88 |
| 2026-11-29 | -$8.35 | -$3.35 |  |  |  |  |  | -$21.49 |
| 2026-11-28 | -$5.00 |  |  |  |  |  |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 |  |  |  |  |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 |  |  |  |  |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 |  |  |  |  |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 |  |  |  |  |  | -$24.16 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-03 move_ai: Will the price of Bitcoin be above $48,000 on December 7? -> No at 0.300 ($5.00)
- 2026-12-03 move_ai_clean: Will the price of Bitcoin be above $48,000 on December 7? -> No at 0.300 ($5.00)
- 2026-12-03 sports_favourite: Valorant: Pcific Esports vs Fire Flux Esports (BO3) - VCT EMEA Kickoff: Türkiye - Qualifier Playoffs -> Fire Flux Esports at 0.711 ($5.00)
- 2026-12-03 crypto_model: Will the price of Bitcoin be between $50,000 and $52,000 on December 5? -> Yes at 0.169 ($1.86)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-03 nothing_happens: Will Trump say "Safe" or "Safest" during the National Christmas Tree Lighting? -> No at 0.642 ($5.00)
- 2026-12-03 crypto_touch: Will Solana dip to $60 on December 3? -> No at 0.584 ($5.00)
- 2026-12-03 nothing_happens_week: Will 320+ ships transit the Suez Canal week of November 30? -> No at 0.792 ($5.00)
- 2026-12-03 ladder_gap: No above 68,000 + every range above, BTC December 5 -> No 68,000 at 0.994 ($4.97)
- 2026-12-03 coin_flip: BNB Up or Down - December 3, 4:30PM-4:35PM ET -> Up at 0.512 ($5.00)
- 2026-12-03 move_ai: Will Elon Musk post 340-359 tweets from November 27 to December 4, 2026? -> No at 0.613 ($5.00)
- 2026-12-02 move_ai_clean: Will the price of XRP be above $0.90 on December 4? -> No at 0.208 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 6 checks, $0.55 of OpenAI credit (limit $1.00 a day). Since the start: 124 checks ($12.37 spent in all); on 69 the AI beat the price by 5c or more and 68 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 32 of the 124 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 93 with a result: AI error 0.263, market price 0.196 (lower is better; always saying 50% scores 0.250); the AI was closer on 32.
- Checks where it saw no betting odds, 66 with a result: AI error 0.257, market price 0.182 (lower is better; always saying 50% scores 0.250); the AI was closer on 23.
31 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5923 | 5487/5923 | -1.1% | -$330.73 | 27 | 23 | FAIL |
| 2 | safe_no_week | 2299 | 2174/2299 | -1.2% | -$140.20 | 28 | 245 | FAIL |
| 3 | follow_move | 1076 | 651/1076 | -5.1% | -$272.59 | 28 | 125 | FAIL |
| 4 | follow_move_big | 526 | 346/526 | -5.7% | -$150.67 | 17 | 71 | FAIL |
| 5 | follow_move_2 | 645 | 382/645 | -9.0% | -$288.56 | 17 | 122 | FAIL |
| 6 | fade_move | 1194 | 387/1194 | -10.4% | -$619.32 | 28 | 145 | FAIL |
| 7 | sports_underdog | 4481 | 1081/4481 | -10.9% | -$2438.94 | 26 | 7 | FAIL |
| 8 | follow_move_crypto | 203 | 111/203 | -16.8% | -$170.29 | 17 | 40 | FAIL |
| 9 | weather_forecast | 1578 | 823/1578 | -19.3% | -$1504.58 | 26 | 52 | FAIL |
| 10 | follow_move_cheap | 377 | 104/377 | -25.2% | -$475.15 | 17 | 90 | FAIL |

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
