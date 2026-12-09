#!/usr/bin/env python3
# Why it is funny: procrastination is reframed as a solemn scientific
# experiment — and the experiment's deadpan conclusion is that it failed.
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
