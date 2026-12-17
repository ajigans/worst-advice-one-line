"""Writes one line: the worst advice ever actually followed."""

import os

LINE = "'Trust me, I can cut hair,' said my brother; my passport photo now requires an explanation."


def main():
    line = LINE.strip()
    assert "\n" not in line, "the entry must be exactly one line"
    assert 1 <= len(line) <= 140, "the entry must fit the 140-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
