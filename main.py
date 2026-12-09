#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "I once argued with a printer for twenty minutes, lost, and then apologized to it out loud, no machine would ever be that embarrassingly human."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
