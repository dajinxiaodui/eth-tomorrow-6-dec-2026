#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins $3.

Writes one short ETH forecast for the next day to /output/entry.txt.

The forecast is written from scratch for this competition: a single clear
call (a relief bounce), one causal mechanism (the liquidation cascade that
drove the sell-off is spent, so short covering and pivot buyers lift price
back toward the recent high), and a concrete, checkable invalidation level
(an hourly close below the pivot support). No network access, no external
data: the text is embedded here and written out verbatim.
"""

import os
import sys

ENTRY = (
    "Call: ETH bounces to $1,420 tomorrow (from ~$1,340 now). "
    "The Dec 4-5 flush cut ETH ~19% in a week to $1,245, liquidating about "
    "$600M of longs - forced selling, not fresh conviction, drove the move. "
    "With the cascade spent and perps reset, short covering meets buyers "
    "defending the $1,312 pivot as Monday liquidity returns, lifting price "
    "back toward the $1,424 high. Invalidation: an hourly close below "
    "$1,276 - if the pivot fails, the flush is not over and the bounce "
    "call is wrong."
)


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry is {len(text)} chars, must be 1-600")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
