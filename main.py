#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why this rule works: forcing the bug into one plain sentence strips away
# the untested story you have been telling yourself, so the first thing you
# check is the assumption, not the code.
LINE = "If you cannot explain the bug to a rubber duck in one sentence, you do not understand the bug, you just have a favorite theory."


def write_entry(path="/output/entry.txt"):
    """Write the one-line entry, creating the output directory if needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
