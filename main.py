#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "If you cannot explain the bug to a rubber duck in one sentence, you do not understand the bug, you just have a favorite theory."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
