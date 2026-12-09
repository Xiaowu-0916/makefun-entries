#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "He works fourteen hours a day to afford a bigger apartment for a cat who only uses the box it came in. I give his life choices two paws down and one nap."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
