#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = "Our standup is fifteen minutes of six people explaining why the thing that was due yesterday is now due tomorrow, with confidence."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
