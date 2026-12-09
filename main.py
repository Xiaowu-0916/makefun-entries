#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why it lands: the phone states a painfully true owner habit (checking it
# 147 times a day), then flips the blame — dying at 4 p.m. is not a battery
# problem, it is the phone crying for help. One setup, one earned twist.
LINE = "You check me 147 times a day and still act surprised when I die at 4 p.m., I am not a phone, I am a cry for help with a battery."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
