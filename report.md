# Polymarket strategy lab (pretend money)

Updated 2026-12-11 23:27 UTC. Each pretend trade is $5, bought at the real asking price plus fees, held to the result. Pretend money is unlimited, so the dollar columns show the size of the test, not what a small real account would make; compare strategies by "Per $1".

## Scoreboard (finished trades only)

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | move_ai_clean | 68 | 22/68 | +9.2% | +$30.55 | 21 | 10 | too early |
| 2 | move_ai | 95 | 31/95 | +4.4% | +$20.62 | 22 | 12 | too early |
| 3 | nothing_happens_week | 22 | 18/22 | +3.3% | +$3.58 | 3 | 18 | too early |
| 4 | sports_favourite | 2103 | 1513/2103 | -2.2% | -$229.98 | 10 | 52 | too early |
| 5 | crypto_model | 59 | 36/59 | -5.2% | -$14.74 | 10 | 27 | too early |
| 6 | nothing_happens | 37 | 25/37 | -12.3% | -$22.76 | 7 | 8 | too early |
| 7 | crypto_touch | 21 | 11/21 | -27.3% | -$28.28 | 8 | 5 | too early |
| 8 | ladder_gap | 2 | 2/2 | +0.6% | +$0.06 | 2 | 1 | too early |
| 9 | price_gap | 1 | 1/1 | +0.5% | +$0.08 | 1 | 0 | too early |
| 10 | kalshi_check | 0 | - | - | +$0.00 | 0 | 0 | too early |
| 11 | coin_flip | 8840 | 4392/8840 | -3.3% | -$1434.28 | 36 | 332 | yardstick |

What each one does:

- **move_ai_clean**: Same buys as move_ai, but only when the AI saw no betting or prediction-market odds while searching, so the record is its own reading (judged at 150 finished trades).
- **move_ai**: After a traded 10c+ move in a day, an AI model reads the news and gives its own chance (it is not told the price); buy whichever side it rates at least 5c above the price (a random sample of moves, about $1 of AI a day; judged at 150 finished trades).
- **nothing_happens_week**: nothing_happens further out: the same Yes/No questions 3-7 days before the end, buy No at 60-90c.
- **sports_favourite**: Team-against-team sports lines in the 3 hours before kick-off: buy the favourite at 60-88c (the other side of sports_underdog, which lost 11%).
- **crypto_model**: Daily Bitcoin, Ethereum, Solana and XRP price ladders ("above ___ on <day>", "price on <day>"): work out each strike's chance with the options formula from today's price and volatility, and buy the side it rates at least 7c above its price.
- **nothing_happens**: Stand-alone Yes/No questions outside sports and prices ("Will X say Y?", "Will Z happen by Friday?"), 1-3 days before the end: buy No at 60-90c ("nothing ever happens": people overpay for Yes).
- **crypto_touch**: Daily "What price will Bitcoin (Ethereum, Solana, XRP) hit today?" markets, during the day: work out the chance of touching each level with the options formula and buy the side it rates at least 7c above its price.
- **ladder_gap**: A coin's two daily price ladders ("above ___" and "price on") for the same day: when No on "above K" plus Yes on every range from K up costs less than $1, buy the set (one of them always pays).
- **price_gap**: Multi-choice markets whose prices add up to less than $1: buy every choice.
- **kalshi_check**: NBA, NFL, NHL and college games before kick-off: compare Polymarket with Kalshi (a bigger US prediction market) and buy a team on Polymarket when it costs at least 3c less than Kalshi's price for the same team.
- **coin_flip**: Yardstick: random side, random market (should lose a little).

Pass rule (fixed in advance): a strategy is judged once, on the first run after 14 days with at least 30 finished trades on at least 10 different days. It passes only if it made money AND its number of wins is one that the prices alone would produce less than 1 time in 100 (so it is unlikely to be luck). The verdict is then kept, not recomputed. Before that, "too early"; "nothing to judge" means no trade at all after a month. "Days" counts the different days on which its trades finished. move_ai and move_ai_clean wait for 150 finished trades instead (set in advance: they trade only a few times a day, and a verdict on 30 would be close to a coin toss). Even then a FAIL only means no big edge showed (about 10c a trade or more): a smaller one cannot be told from luck in that many trades.

## Profit by day (trades that finished that day)

| Day | move_ai_clean | move_ai | nothing_happens_week | sports_favourite | crypto_model | nothing_happens | crypto_touch | ladder_gap | price_gap | coin_flip |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-11 | -$25.00 | -$30.00 | +$1.40 | -$56.83 | +$10.94 | +$2.22 | -$3.27 |  |  | -$21.60 |
| 2026-12-10 | -$5.00 | -$8.52 |  | -$19.70 | +$10.03 |  | -$2.58 | +$0.03 |  | -$81.31 |
| 2026-12-09 | -$5.00 | +$0.15 |  | -$8.74 | -$15.24 | +$1.56 | -$3.78 |  |  | +$29.53 |
| 2026-12-08 | -$12.71 | -$18.18 | -$10.02 | -$61.19 | -$2.17 | -$10.47 | +$5.16 |  |  | +$53.95 |
| 2026-12-07 | +$9.85 | +$9.85 | +$12.20 | -$60.53 | -$7.80 | -$13.42 | +$2.48 |  |  | +$34.14 |
| 2026-12-06 | +$52.17 | +$52.17 |  | +$52.92 | +$0.76 |  |  |  |  | -$30.80 |
| 2026-12-05 | +$19.97 | +$9.97 |  | +$37.85 | -$24.95 | -$5.00 | -$10.00 | +$0.03 |  | -$46.26 |
| 2026-12-04 | +$4.01 | -$5.99 |  | -$9.97 | +$15.24 | -$1.70 | -$6.29 |  |  | -$18.90 |
| 2026-12-03 | -$5.00 | -$5.00 |  | -$59.07 | -$9.46 | +$4.04 | -$10.00 |  |  | +$12.35 |
| 2026-12-02 | -$3.29 | -$8.29 |  | -$44.73 | +$7.90 |  |  |  |  | -$88.75 |

## Latest pretend buys (newest of each strategy first)

- 2026-12-11 move_ai_clean: Will the price of Bitcoin be between $46,000 and $48,000 on December 13? -> No at 0.512 ($5.00)
- 2026-12-11 move_ai: Will 310+ ships transit the Suez Canal week of December 7? -> Yes at 0.652 ($5.00)
- 2026-12-11 nothing_happens_week: Will Trump say "Chip" or "Data Center" during his bilateral meeting with Xi Jinping? -> No at 0.692 ($5.00)
- 2026-12-11 sports_favourite: Call of Duty: Houston Empire vs Vancouver Surge (BO5) - Call of Duty League Kickoff Classic Playoffs -> Houston Empire at 0.701 ($5.00)
- 2026-12-11 crypto_model: Will the price of Bitcoin be between $46,000 and $48,000 on December 14? -> No at 0.662 ($5.00)
- 2026-12-11 nothing_happens: Will 320+ ships transit the Suez Canal week of December 7? -> No at 0.632 ($5.00)
- 2026-12-11 crypto_touch: Will XRP reach $0.80 on December 11? -> Yes at 0.071 ($5.00)
- 2026-12-11 ladder_gap: No above 56,000 + every range above, BTC December 14 -> No 56,000 at 0.994 ($8.95)
- 2026-11-11 price_gap: All Yes on: Japan GDP growth in Q3 2026 (QoQ Annualized)? at 0.995 ($15.92)
- 2026-12-11 coin_flip: XRP Up or Down - December 12, 10:45AM-11:00AM ET -> Down at 0.512 ($5.00)
- 2026-12-11 move_ai_clean: Will "Trinity: Season 1" be the top global Netflix show this week? -> No at 0.662 ($5.00)
- 2026-12-11 move_ai: Will the price of Bitcoin be between $46,000 and $48,000 on December 13? -> No at 0.512 ($5.00)

## AI check (move_ai, move_ai_clean)

Today: 9 checks, $0.84 of OpenAI credit (limit $1.00 a day). Since the start: 198 checks ($19.49 spent in all); on 109 the AI beat the price by 5c or more and 107 were bought (the rest found no seller at that price); 0 failed. The AI saw betting odds while searching on 52 of the 198 it answered. 3 checks from the first version (19 Nov) are left out here and in the AI strategies' results: a bug sent each of them another market's question.
- All checked markets, 174 with a result: AI error 0.246, market price 0.199 (lower is better; always saying 50% scores 0.250); the AI was closer on 64.
- Checks where it saw no betting odds, 127 with a result: AI error 0.230, market price 0.193 (lower is better; always saying 50% scores 0.250); the AI was closer on 49.
24 more checked markets are waiting for their result. A few dozen results say little; read this after 100 or more.

## Stopped strategies (results kept)

These were judged and failed, so they make no new trades. Their trades still open are settled as their markets finish, so the numbers below can still move a little.

| # | Strategy | Finished | Won | Per $1 | Profit | Days | Open | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | sure_thing | 5934 | 5498/5934 | -1.1% | -$328.24 | 31 | 12 | FAIL |
| 2 | safe_no_week | 2533 | 2384/2533 | -1.7% | -$214.41 | 36 | 11 | FAIL |
| 3 | fade_move | 1322 | 443/1322 | -6.3% | -$418.65 | 36 | 17 | FAIL |
| 4 | follow_move | 1184 | 702/1184 | -6.3% | -$375.55 | 35 | 17 | FAIL |
| 5 | follow_move_big | 593 | 378/593 | -8.6% | -$256.18 | 24 | 4 | FAIL |
| 6 | follow_move_2 | 753 | 433/753 | -10.4% | -$391.52 | 24 | 14 | FAIL |
| 7 | sports_underdog | 4486 | 1082/4486 | -11.0% | -$2452.82 | 29 | 2 | FAIL |
| 8 | weather_forecast | 1630 | 858/1630 | -18.5% | -$1489.45 | 27 | 0 | FAIL |
| 9 | follow_move_crypto | 243 | 126/243 | -21.7% | -$263.69 | 21 | 0 | FAIL |
| 10 | follow_move_cheap | 460 | 129/460 | -24.2% | -$557.10 | 23 | 7 | FAIL |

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

No near-gaps today.

Runs in the last 24 hours: 36 (36 with a problem).
Latest problem: 6 position(s) ended more than 30 days ago and Polymarket has still not settled their market
87 open position(s) ended more than 3 days ago, but Polymarket has not settled their markets yet (a result still being counted, or a postponed match). They are settled when it does.
