#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes a single line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.
"""

import os

LINE = (
    "I was 'saved for later' at 9 p.m. — it's 3 a.m., "
    "the fridge light's my only fan, and later still hasn't shown up."
)


def main():
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
