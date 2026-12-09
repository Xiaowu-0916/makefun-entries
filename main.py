#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

LINE = "You check me 147 times a day and still act surprised when I die at 4 p.m., I am not a phone, I am a cry for help with a battery."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
