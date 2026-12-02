#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

When run, writes the microwave's one-line excuse to /output/entry.txt.
"""

import os

LINE = (
    "I've spun for three minutes straight and your soup is still cold \u2014 "
    "at this point I'm just a very loud plate warmer with a light inside."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
