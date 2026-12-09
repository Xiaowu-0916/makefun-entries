#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

from pathlib import Path

LINE = "He is a grey tabby who answers to nothing, supervises every meal from the exact center of the kitchen, and has filed three formal complaints about the vacuum by sitting on it."

if __name__ == "__main__":
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)
