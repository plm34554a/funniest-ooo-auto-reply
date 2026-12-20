#!/usr/bin/env python3
"""Write one funny out-of-office auto-reply line to /output/entry.txt."""

import os

LINE = (
    "I'm out of office — even my auto-reply requested PTO — so your email "
    "will be lovingly ignored until Monday, when I'll bravely pretend I "
    "read it all in chronological order."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
