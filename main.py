#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "Steep jasmine and rose in jojoba oil for a week, add a drop of vanilla, and wear it like you own the room, that is the whole secret."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
