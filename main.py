#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry.

Writes one short English Bitcoin outlook to /output/entry.txt.
Deterministic: the text is a fixed constant, so every run writes the
same bytes. No network, no randomness, no input files.
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 December 2026, up about 7% in a day "
    "after a violent weekend: it fell to $40,953, its lowest since January "
    "2024, on AI-encryption fears, then bounced. Down "
    "about 38% in 30 days and roughly 60% below its October 2025 peak near "
    "$126,000.\n"
    "\n"
    "Three drivers decide the next 18 days. ETF flows: US spot ETFs lost a "
    "record $6.2B in November and $1.38B in early December, but a $190M "
    "inflow on 2 December broke a ten-session outflow streak. Supply: the "
    "April 2024 halving caps new issuance at 3.125 BTC per block, about 450 "
    "a day; next halving 2028. Liquidity: thin year-end books amplify small "
    "flows.\n"
    "\n"
    "Call for Christmas Day 2026: $52,000, range $44,000-$58,000, confidence "
    "about 55%. Wrong if ETF outflows top $500M a day, or BTC closes below "
    "$41,000."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
