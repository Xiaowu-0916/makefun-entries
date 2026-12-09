#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

from pathlib import Path

# Why this line works: one exact cat (a grey tabby who answers to nothing),
# one exact habit (supervising every meal from the kitchen's center), and one
# exact crime (filing complaints about the vacuum by sitting on it).
# Specific, observed, funny — no other cat could wear it.
LINE = "He is a grey tabby who answers to nothing, supervises every meal from the exact center of the kitchen, and has filed three formal complaints about the vacuum by sitting on it."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
