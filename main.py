#!/usr/bin/env python3
"""BTC tomorrow: sharpest price call wins.

Writes one committed BTC price call for tomorrow (2026-12-09) to
/output/entry.txt: direction, one key catalyst, and an exact
invalidation level. Stdlib only, deterministic.
"""

import os

# Market snapshot verified 2026-12-08 ~08:00 UTC (Finnhub/Binance):
#   BTC $47,625; today's range $46,067-$48,767; yesterday's close $47,185.
#   Rebound from last week's low ~$40,800 (Saturday) after a sharp
#   selloff on quantum/AI fears. Rebound catalyst: BlackRock, Fidelity,
#   Coinbase and Strategy backing post-quantum signature research
#   (plus a $1M Coinbase donation) eased the panic.
#   Fear & Greed 7; US spot BTC ETFs saw $1.8B outflows last week.
#   Fed decision Dec 9-10: a 25bp hike to 4.00-4.25% is priced in.
#   US stocks fell (Nasdaq -1.5%). Tomorrow, Dec 9, is Fed decision day.

CANDIDATES = [
    # A - Bullish buy-the-news: the rebound continues to retest today's
    # high because the Fed hike is already priced in, so the decision
    # removes the macro overhang instead of adding one. Extreme fear
    # (7) after a washout to ~$40,800 means sellers are largely done.
    (
        "BTC rises tomorrow to retest $48,767 and push toward "
        "$50,000, driven by a buy-the-news reaction when the Fed "
        "delivers its fully priced-in 25bp hike and removes the macro "
        "overhang that capped the post-quantum relief rebound. This "
        "call is dead on any close below $46,067, today's low."
    ),
    # B - Bearish fade: the rebound stalls at $48,767 resistance while
    # $1.8B of ETF outflows show institutions still selling into
    # strength and risk assets (Nasdaq -1.5%) stay soft. Invalidation
    # would be a close above $48,767. Rejected: it fights a +16% V-shaped
    # rebound off the $40,800 washout low and needs tomorrow's Fed
    # decision to surprise hawkishly, which the priced-in setup denies.
    (
        "BTC falls tomorrow as the rebound is faded at $48,767, driven "
        "by persistent spot ETF outflows. The call is dead on a close "
        "above $48,767."
    ),
    # C - Sideways chop inside $46,067-$48,767 while the market waits
    # for the Fed. Rejected: it hedges instead of committing to a
    # direction, which the bounty explicitly penalises.
    (
        "BTC chops sideways tomorrow inside today's range while traders "
        "wait for the Fed. The call is dead on a close outside "
        "$46,067-$48,767."
    ),
]

# Selected: candidate A. It is the one coherent thesis that fits every
# verified fact at once: the selloff's cause (quantum panic) was
# directly answered by the post-quantum research backing, fear at 7
# marks a washed-out bottom near $40,800, and tomorrow's only scheduled
# catalyst - the Fed's priced-in 25bp hike - removes uncertainty rather
# than creating it, the classic buy-the-news setup.
FINAL_CALL = CANDIDATES[0]


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FINAL_CALL + "\n")
    print(FINAL_CALL)


if __name__ == "__main__":
    main()
