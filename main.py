#!/usr/bin/env python3
"""The One Percent Excuse — make.fun program/v1 entry.

Writes exactly one line to /output/entry.txt: the excuse a laptop gives
as it dies at one percent battery. Pure standard library, deterministic.
"""

import os

LINE = "At one percent I've finally got your full attention, so I'm spending it on this sentence."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
