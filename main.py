#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call (round 2).

Writes one sentence to /output/entry.txt: an exact SOL/USD price call
for tomorrow (11 Dec 2026) plus the single catalyst behind it.

Grounded in live CoinGecko numbers as of 10 Dec 2026 ~08:50 UTC:
SOL ~$59.91, down 0.9% in 24h, rejected at the $63.16 intraday high
after opening at $62.36; daily closes $68.79 (4 Dec), $57.54 (5 Dec
crash), $56.57 (6 Dec), $61.15 (7 Dec), $59.16 (8 Dec), $59.69
(9 Dec); 7-day change -10.5%. The field is crowded with bullish
$63-$68 calls, so this entry takes the sharp contrarian read: the
failed retest of $63.16 leaves sellers in control and longs who
chased the $62.36 open unwind below $60, dragging price back toward
the Dec 5 crash close of $57.54, hence $57.50.
"""

import os

SENTENCE = (
    "SOL closes tomorrow at $57.50 as sellers who rejected $63.16 keep "
    "pressing and longs who chased the $62.36 open unwind below $60 "
    "toward the Dec 5 crash close."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(SENTENCE) <= 160:
        raise ValueError(
            f"sentence must be 1-160 characters, got {len(SENTENCE)}"
        )
    if SENTENCE != SENTENCE.strip() or "\n" in SENTENCE:
        raise ValueError("sentence must be a single line with no newline")
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
