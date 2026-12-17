"""Writes one line: the worst advice ever actually followed."""

import os

LINE = "'Trust me, I can cut hair,' said my brother; my passport photo now requires an explanation."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
