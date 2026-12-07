#!/usr/bin/env python3
"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes a short, evidence-based Bitcoin outlook to /output/entry.txt
(1-800 characters, per the competition gate). All prices and dates below
were checked against live market data on 7 Dec 2026 (CoinGecko, Binance
via Finnhub, Reuters).
"""

import os

ENTRY = (
    "Bitcoin trades near $47,000 on 7 Dec 2026 (CoinGecko), up ~7% after "
    "plunging to $40,953 over the weekend, its lowest since January "
    "2024 (Reuters). The 30-day drop is ~38%; 6 Dec closed at $47,201, up "
    "~10% from 5 Dec's $43,079 close, after a 4 Dec swing "
    "from $53,638 to $42,000. Three drivers decide Christmas: (1) the Fed's "
    "December decision - a cut lifts risk assets, a hold keeps pressure on; "
    "(2) spot ETF flows, which turned to outflows in the selloff and must "
    "flip back to sustain a rally; (3) selling exhaustion - $41,000-$42,000 "
    "held twice, but leverage stays fragile after a ~47% YTD drawdown. "
    "Base case: a $44,000-$52,000 grind. Christmas Day call: $48,000, range "
    "$42,000-$54,000, confidence 55%. Wrong if: the Fed holds and outflows "
    "persist (then $38,000), or inflows surge (then $56,000+)."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 800, f"entry is {len(text)} chars, must be 1-800"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"Wrote /output/entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
