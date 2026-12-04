#!/usr/bin/env python3
"""Write one Bitcoin price call to /output/entry.txt."""

import os

ENTRY = (
    "Bitcoin $52,470 at 21:00 WIB, 5 Dec 2026. "
    "BTC trades at $52,095 this morning and is holding above $52,000 support "
    "after dipping to $51,800; the slow grind higher points to a modest +0.7% "
    "drift into the weekend close, unless $51,800 breaks."
)


def main() -> None:
    # Gate: the entry must be 1-280 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 280 and ENTRY.strip(), "entry out of gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
