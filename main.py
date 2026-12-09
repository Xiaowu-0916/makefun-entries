#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

# Why this sentence works: it ties the check-in loop itself to the badge
# reward (a visible streak flame that unlocks rarer frames), so every
# daily check-in visibly builds toward the next badge mint — and skipping
# a day visibly costs the streak, which pulls people back tomorrow.
LINE = "Give every daily check-in a visible streak flame on the passport that grows each day and unlocks a rarer badge frame at 7, 30 and 100 days, so missing a day visibly costs something."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    write_entry()
    print(LINE)
