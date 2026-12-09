#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = "fix: it works on my machine now, and I have already deleted the evidence."
# The joke lands because it is exactly what a Friday 5 PM hotfix sounds like:
# the fix is real, the proof is gone, and nobody is going to ask twice before Monday.


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the commit line to the entry file and return it."""
    output_path = Path(path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    return LINE


if __name__ == "__main__":
    print(write_entry())
