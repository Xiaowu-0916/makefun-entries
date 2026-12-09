#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "The vacuum: one star. Loud, eats my crumbs, shows up uninvited every single day. Would not recommend, but I do chase it, so take that as you will."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
