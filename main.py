#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why it lands: the human grinds for a bigger home, the cat only wanted
# the cardboard box it arrived in — "two paws down and one nap" is the
# review in the cat's own voice, praise and verdict in one breath.
LINE = "He works fourteen hours a day to afford a bigger apartment for a cat who only uses the box it came in. I give his life choices two paws down and one nap."

def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return LINE


if __name__ == "__main__":
    print(write_entry())
