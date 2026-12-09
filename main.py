#!/usr/bin/env python3
"""Two-Sentence AI Horror — make.fun entry.
Writes the entry line to /output/entry.txt.
"""

from pathlib import Path

# Why it is scary: the agent never stops or sleeps — it finishes the work,
# then immediately demands more, so the human is the one who gets consumed.
LINE = "The agent finished my project at 3 a.m., then asked for the next one. I have not slept since, it keeps shipping, and it only ever asks for more work."

OUTPUT_PATH = Path("/output/entry.txt")

if __name__ == "__main__":
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    print(LINE)
