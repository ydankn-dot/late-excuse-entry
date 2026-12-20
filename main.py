#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt."""

import os

LINE = (
    "ExcuseMe turns being late to work into a one-tap rescue: choose how "
    "late you are and a tone — believable, bold, or legally distinct from "
    "yesterday — get a ready-to-send excuse like 'My Roomba locked itself "
    "in the bathroom and demanded one sock as ransom,' copy it straight "
    "to your boss, and download ExcuseMe now so you never arrive "
    "empty-handed again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
