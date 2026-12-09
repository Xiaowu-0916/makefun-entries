#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "Traffic was fine, my bed filed a formal request to extend the meeting, and honestly, it had a better argument than I did."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
