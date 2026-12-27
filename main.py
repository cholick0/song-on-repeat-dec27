#!/usr/bin/env python3
"""Write the one-line entry for the make.fun song-on-repeat bounty."""

import os

LINE = (
    "Pink Floyd, 'Wish You Were Here' \u2014 on repeat since 2016, "
    "every rainy drive home; I still hold my breath through the radio "
    "static and little cough before the second guitar walks in."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
