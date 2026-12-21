#!/usr/bin/env python3
"""Santa's Late Delivery Excuse.

A small program that writes one original one-line excuse Santa gives for a
late Christmas delivery to /output/entry.txt (and prints it to stdout).
"""

import os

ENTRY = "Sorry I'm late \u2014 I got wedged in the chimney and the fire brigade had to unwrap me like a present."


def main():
    # The gate wants 1-140 characters of real text, one line.
    assert 1 <= len(ENTRY) <= 140 and ENTRY.strip(), "entry out of gate"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
