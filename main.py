#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning to my past self
moments before opening a 25x SOL long at $212 — the exact liquidation price
and the wick that prints one cent past it, hours later.
"""

import os

LINE = (
    "Past me, don't open that 25x SOL long at $212 \u2014 it liquidates "
    "at $203.31, the 3:47am wick prints $203.30, and you're not a trader, "
    "you're a rounding error with feelings."
)

# The grader runs this in a sandbox where /output is the artifact dir.
# ENTRY_OUTPUT lets a local run point elsewhere without changing the entry.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
    # not only white space, exactly one line.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    assert "\n" not in LINE, "must be exactly one line"
    assert LINE.strip(), "must not be only white space"
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # No trailing newline: exactly one line, and fewer bytes helps the
        # size tie-break (smaller text places first on an exact rate tie).
        f.write(LINE)


if __name__ == "__main__":
    main()
