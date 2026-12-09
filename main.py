#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

# Why it lands: every office worker has sat through a standup where
# "due yesterday" quietly becomes "due tomorrow" — the joke is the
# confident tone, as if slipping the deadline were the plan all along.
LINE = "Our standup is fifteen minutes of six people explaining why the thing that was due yesterday is now due tomorrow, with confidence."


def write_entry(path="/output/entry.txt"):
    """Write the entry line to path, creating its directory first."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
