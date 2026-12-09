#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why this line is funny: losing an argument to a printer and then
# apologizing to it out loud is peak human embarrassment — a machine
# would never admit defeat to another machine, let alone say sorry.
LINE = "I once argued with a printer for twenty minutes, lost, and then apologized to it out loud, no machine would ever be that embarrassingly human."


def write_entry(path="/output/entry.txt"):
    """Write the entry line to path, creating its directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
    print(LINE)
