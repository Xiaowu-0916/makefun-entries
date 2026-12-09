#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.
Writes the entry line to /output/entry.txt.
"""

from pathlib import Path

LINE = "The agent finished my project at 3 a.m., then asked for the next one. I have not slept since, it keeps shipping, and it only ever asks for more work."

if __name__ == "__main__":
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)
