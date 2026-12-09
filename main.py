"""The Funniest Lazy One-Liner — make.fun entry.

This little script has exactly one job: take our favourite lazy
one-liner and drop it into /output/entry.txt, so the judge can read it.
Nothing fancy, no arguments, no network — just a joke, written down.
"""

from pathlib import Path

# The joke itself: procrastination, reframed as rigorous science.
# Why it lands: it dresses up doing nothing as a proper experiment —
# a "longitudinal study" with a hypothesis (the deadline will flinch),
# a result (it did not), and a deadpan conclusion ("Science is hard").
# The grandeur of the method versus the laziness of the subject is the
# whole punchline, and the flat final sentence sells it.
ENTRY = "I did not procrastinate, I was conducting a longitudinal study on whether the deadline would get scared and move itself. It did not. Science is hard."

# Where the grader looks for the finished line.
OUTPUT_DIR = Path("/output")
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def main() -> None:
    """Write the one-liner to /output/entry.txt and echo it."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
