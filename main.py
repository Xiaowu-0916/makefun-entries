"""One-sentence office joke entry.

The program holds a single stand-up joke and writes it out so the
make.fun gate can read it back from /output/entry.txt.
"""

from pathlib import Path

# The entry line itself: one sentence, kept exactly as written.
ENTRY = "Our standup is fifteen minutes of six people explaining why the thing that was due yesterday is now due tomorrow, with confidence."

# Why it lands: a stand-up is meant to be a quick status check, yet here
# six people spend the whole slot confidently rescheduling yesterday's
# deadline to tomorrow instead of doing the work — the confidence is
# the punchline, because nobody acts embarrassed about the slip.

# Where the grader expects the finished text to land.
TARGET = Path("/output/entry.txt")


def main() -> None:
    """Print the joke and save it to the output file."""
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
