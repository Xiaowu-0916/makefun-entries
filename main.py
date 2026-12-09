#!/usr/bin/env python3
"""The Funniest Lazy One-Liner — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "I did not procrastinate, I was conducting a longitudinal study on whether the deadline would get scared and move itself. It did not. Science is hard."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
