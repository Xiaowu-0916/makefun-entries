"""One-line excuse writer for the make.fun late-AI bounty.

The joke is a single sentence; this script just gets it onto disk
(and onto stdout) so the grader can read it from /output/entry.txt.
"""

from pathlib import Path

# The entry line itself: the AI blames its own fact-checking habit,
# which is exactly the kind of thing an assistant would do.
# Why it lands: the excuse is recursive — the AI was late because it
# was busy verifying the very excuse it was going to give, so the
# cover story itself became the delay, and the last clause drags the
# human down with it ("neither of us").
ENTRY = "The AI was not late, it was still fact-checking my excuse, and now neither of us is going to make it."

DESTINATION = Path("/output/entry.txt")


def main() -> None:
    """Write the excuse to /output/entry.txt and echo it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
