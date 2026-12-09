#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# The line works because it names real Madam Moiselle notes (jasmine, rose,
# vanilla) and gives a concrete, followable step — a week-long steep in
# jojoba oil — instead of vague perfume talk.
LINE = "Steep jasmine and rose in jojoba oil for a week, add a drop of vanilla, and wear it like you own the room, that is the whole secret."


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return LINE


if __name__ == "__main__":
    print(write_entry())
