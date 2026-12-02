# Polymarket strategy lab (pretend money)

Updated 2026-12-02 22:07 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai | 57 | 18/57 | +5.8% | +$16.18 | 13 | 8 | too early |
| 2 | move_ai_clean | 41 | 12/41 | -1.4% | -$2.74 | 12 | 7 | too early |
| 3 | sports_favourite | 121 | 80/121 | -10.9% | -$66.17 | 1 | 87 | too early |
| 4 | crypto_model | 3 | 3/3 | +52.7% | +$7.90 | 1 | 1 | too early |
| 5 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 6 | nothing_happens | 0 | - | - | +$0.00 | 0 | 4 | too early |
| 7 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 8 | coin_flip | 6303 | 3130/6303 | -4.1% | -$1296.82 | 27 | 271 | yardstick |

What each one does:

- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai | move_ai_clean | sports_favourite | crypto_model | price_gap | coin_flip |
|---|---|---|---|---|---|---|
| 2026-12-02 | -$8.29 | -$3.29 | -$66.17 | +$7.90 |  | -$20.22 |
| 2026-12-01 | -$18.68 | -$21.80 |  |  |  | -$14.77 |
| 2026-11-30 | -$10.93 | -$26.11 |  |  |  | -$26.88 |
| 2026-11-29 | -$8.35 | -$3.35 |  |  |  | -$21.49 |
| 2026-11-28 | -$5.00 |  |  |  |  | -$60.29 |
| 2026-11-27 | +$22.14 | +$27.14 |  |  |  | -$42.01 |
| 2026-11-26 | -$15.00 | -$15.00 |  |  |  | -$41.54 |
| 2026-11-25 | +$34.67 | +$34.67 |  |  |  | -$14.93 |
| 2026-11-24 | -$13.69 | -$2.27 |  |  |  | -$24.16 |
| 2026-11-23 | -$25.00 | -$15.00 |  |  |  | +$82.59 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-02 move_ai: Will the price of XRP be above $0.90 on December 4? -> No at 0.208 ($5.00)
- 2026-12-02 move_ai_clean: Will the price of XRP be above $0.90 on December 4? -> No at 0.208 ($5.00)
- 2026-12-02 sports_favourite: Northern Kentucky Norse vs. Oakland Golden Grizzlies -> Oakland Golden Grizzlies at 0.720 ($5.00)
- 2026-12-02 crypto_model: Will the price of Ethereum be between $1,600 and $1,700 on December 6? -> No at 0.562 ($5.00)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-02 nothing_happens: Will Trump say "China" 5+ times during the TSMC Arizona groundbreaking? -> No at 0.602 ($5.00)
- 2026-12-02 coin_flip: Counter-Strike: FURIA vs Natus Vincere (BO3) - PGL Major Singapore Stage 3 -> FURIA at 0.572 ($5.00)
- 2026-11-30 move_ai: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-11-30 move_ai_clean: Will Tesla, Inc. (TSLA) hit (HIGH) $420 Week of November 30 2026? -> Yes at 0.769 ($5.00)
- 2026-12-02 sports_favourite: M15 San Diego, CA: Noah Zamora vs Nicolas Baena -> Noah Zamora at 0.856 ($5.00)
- 2026-12-02 crypto_model: Will the price of Bitcoin be above $60,000 on December 2? -> No at 0.732 ($5.00)
- 2026-12-02 nothing_happens: Will Trump say "Xi" or "China" 5+ times during his Reagan National Defense Forum keynote? -> No at 0.602 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 9 checks, $0.79 of OpenAI credit (limit $1.00 a day). Since the start: 118 checks ($11.82 spent in all); on 65 the AI beat the price by 5c or more and 65 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 29 of the 118 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 92 with a result: AI error 0.261, market price 0.193 (lower is better; always saying 50% scores 0.250); the AI was closer on 31.
- Checks where it saw no betting odds, 65 with a result: AI error 0.254, market price 0.177 (lower is better; always saying 50% scores 0.250); the AI was closer on 22.
26 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5856 | 5426/5856 | -1.1% | -$319.32 | 26 | 90 | FAIL |
| 2 | safe_no_week | 2257 | 2133/2257 | -1.3% | -$147.38 | 27 | 287 | FAIL |
| 3 | follow_move | 1068 | 650/1068 | -4.5% | -$240.04 | 27 | 133 | FAIL |
| 4 | follow_move_big | 519 | 344/519 | -5.0% | -$129.31 | 16 | 78 | FAIL |
| 5 | follow_move_2 | 637 | 381/637 | -8.0% | -$256.01 | 16 | 130 | FAIL |
| 6 | sports_underdog | 4480 | 1081/4480 | -10.9% | -$2433.94 | 25 | 8 | FAIL |
| 7 | fade_move | 1184 | 380/1184 | -11.3% | -$666.12 | 27 | 155 | FAIL |
| 8 | follow_move_crypto | 200 | 111/200 | -15.5% | -$155.29 | 16 | 43 | FAIL |
| 9 | weather_forecast | 1538 | 802/1538 | -19.3% | -$1464.70 | 25 | 92 | FAIL |
| 10 | follow_move_cheap | 374 | 104/374 | -24.6% | -$460.15 | 16 | 93 | FAIL |

- **sure_thing** (stopped 2026-12-02): Buy the almost-sure side (90-97c) in the last 24 hours (sports and other markets).
- **safe_no_week** (stopped 2026-12-02): Buy the almost-sure side (92-98.5c), 1-7 days before the end, no sports.
- **follow_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went up.
- **follow_move_big** (stopped 2026-12-02): follow_move, only after a 20c+ move in a day (from 17 Nov).
- **follow_move_2** (stopped 2026-12-02): Same as follow_move, restarted on 17 Nov so it is judged on new trades only.
- **sports_underdog** (stopped 2026-12-02): Buy the cheap side (15-35c) of sports games in the 3 hours before kick-off (history says this loses; kept as a check).
- **fade_move** (stopped 2026-12-02): After a traded 10c+ move in a day, buy the side that went down.
- **follow_move_crypto** (stopped 2026-12-02): follow_move, Bitcoin, Ethereum, Solana, XRP and Dogecoin markets only (from 17 Nov).
- **weather_forecast** (stopped 2026-12-02): Daily temperature markets, before the day starts: buy No on a range when 82 weather-model runs give it 10c+ less chance than the market (or Yes when they give it 10c+ more), with and without allowing for model error; in practice nearly always No against the market favourite.
- **follow_move_cheap** (stopped 2026-12-02): follow_move, only when the side that went up costs 50c or less (from 17 Nov).

## Price gaps seen today

No near-gaps today.

Runs in the last 24 hours: 36 (0 with a problem).
41 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
