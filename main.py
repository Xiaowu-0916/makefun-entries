#!/usr/bin/env python3
"""Friday 5 PM Hotfix: the sharpest one-line commit message — make.fun entry.
Writes the one-line entry to /output/entry.txt and prints it.
"""

from pathlib import Path

LINE = "fix: it works on my machine now, and I have already deleted the evidence."

if __name__ == "__main__":
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)
