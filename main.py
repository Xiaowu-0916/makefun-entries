#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = "The AI was not late, it was still fact-checking my excuse, and now neither of us is going to make it."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
