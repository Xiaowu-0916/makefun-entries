#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = "My deadline did not slip, it was rescheduled by a committee of one cat, three Slack threads, and a deploy that only fails on Fridays."

if __name__ == "__main__":
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)
