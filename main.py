"""Late Again: The One-Line Excuse-Off.

Writes one (very formal) excuse for arriving late to /output/entry.txt.
The excuse is a single sentence, well under the 140-character cap.
"""

from pathlib import Path

# Why this line lands: it opens by clearing the usual suspect (traffic was
# fine), then escalates the bed from a lazy excuse into a bureaucrat that
# filed paperwork — and the punchline concedes the bed actually argued
# better than its owner, so the speaker loses to their own mattress.
# The line itself: the bed filed the paperwork, and honestly, it won.
ENTRY = "Traffic was fine, my bed filed a formal request to extend the meeting, and honestly, it had a better argument than I did."

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    """Make sure /output exists, then write the excuse and echo it."""
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
