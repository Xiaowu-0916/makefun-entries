#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = "Give every daily check-in a visible streak flame on the passport that grows each day and unlocks a rarer badge frame at 7, 30 and 100 days, so missing a day visibly costs something."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
