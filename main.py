#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

from pathlib import Path

# Why it lands: it blames a grand "committee" for a missed deadline, then
# the committee turns out to be a cat, three Slack threads, and a deploy
# that only ever breaks on Fridays — specific, sayable, and it escalates.
LINE = "My deadline did not slip, it was rescheduled by a committee of one cat, three Slack threads, and a deploy that only fails on Fridays."


def write_entry() -> Path:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    return output_path


if __name__ == "__main__":
    write_entry()
    print(LINE)
