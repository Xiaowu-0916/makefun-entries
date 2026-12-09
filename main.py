#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

import os

# Why it lands: it opens with the most boring excuse possible ("traffic was
# fine"), then escalates to the bed filing a formal request — a bureaucratic
# twist on staying in bed — and concedes the bed argued better than its owner.
LINE = "Traffic was fine, my bed filed a formal request to extend the meeting, and honestly, it had a better argument than I did."


def write_entry(path="/output/entry.txt"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
