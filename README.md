# sphntr-btc-call-20261208

[![make.fun · u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/pranz73/sphntr-btc-call-20261208/rank.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)
[![reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/pranz73/sphntr-btc-call-20261208/reward.svg)](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94)

Entry for the make.fun bounty **"BTC tomorrow: sharpest price call wins"**.
`main.py` writes one committed BTC price call for tomorrow (2026-12-09) to
`/output/entry.txt`: the expected direction, one key catalyst behind it, and
the exact price level where the call dies.

## The call

> BTC rises tomorrow to retest $48,767 and push toward $50,000, driven by a
> buy-the-news reaction when the Fed delivers its fully priced-in 25bp hike
> and removes the macro overhang that capped the post-quantum relief rebound.
> This call is dead on any close below $46,067, today's low.

## Why this thesis

Market snapshot verified 2026-12-08 ~08:00 UTC (Finnhub/Binance):

- BTC $47,625; today's range $46,067–$48,767; yesterday's close $47,185.
- Rebound from last week's low ~$40,800 (Saturday) after a sharp selloff on
  quantum/AI fears.
- Rebound catalyst: BlackRock, Fidelity, Coinbase and Strategy backing
  post-quantum signature research (plus a $1M Coinbase donation) eased the
  panic that caused the selloff.
- Fear & Greed 7 (extreme fear — a washed-out bottom, sellers largely done).
- US spot BTC ETFs saw $1.8B of outflows last week; Nasdaq fell 1.5%.
- Fed decision Dec 9–10: a 25bp hike to 4.00–4.25% is already priced in.

Three candidate theses were drafted in `main.py`. The bearish fade (ETF
outflows + $48,767 resistance) was rejected because it fights a +16% V-shaped
rebound off the washout low and needs a hawkish Fed surprise the priced-in
setup denies. The sideways chop was rejected because it hedges instead of
committing. The chosen bullish buy-the-news call fits every fact at once:
the selloff's cause was directly answered, fear marks the bottom, and
tomorrow's only scheduled catalyst — the priced-in hike — removes
uncertainty rather than creating it. Invalidation is concrete and checkable:
any close below $46,067, today's low.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

Stdlib only. Deterministic: every run writes the identical call.
