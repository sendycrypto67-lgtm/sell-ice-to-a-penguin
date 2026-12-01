#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single line (141 characters, within the 1-199 gate) to
/output/entry.txt: a pitch that sells ice to a penguin.

The line:
    Yes, you live on ice. But yours tastes of nothing and it's
    melting -- mine is mango, fits in your flipper, and comes with
    a lifetime warranty.
"""

import os

LINE = (
    "Yes, you live on ice. But yours tastes of nothing and it's "
    "melting \u2014 mine is mango, fits in your flipper, and comes "
    "with a lifetime warranty."
)


def main() -> None:
    # The gate refuses anything outside 1-199 characters, so fail loudly
    # here rather than shipping an invalid entry.
    assert 1 <= len(LINE) <= 199, f"entry is {len(LINE)} chars, gate is 1-199"
    # No trailing newline: the gate counts every character in the file,
    # so the file must hold exactly the line, nothing else.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
