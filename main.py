#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

# The joke: the AI blames its own fact-checking for the delay, so the
# excuse and the lateness are the same thing — and now both of us are late.
LINE = "The AI was not late, it was still fact-checking my excuse, and now neither of us is going to make it."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
