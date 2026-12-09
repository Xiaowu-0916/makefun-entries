#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why it lands: the dog hands out one star, then immediately confesses to
# chasing the vacuum every day — the verdict and the behaviour contradict
# each other, which is the whole joke.
LINE = "The vacuum: one star. Loud, eats my crumbs, shows up uninvited every single day. Would not recommend, but I do chase it, so take that as you will."


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
