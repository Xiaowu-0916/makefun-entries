"""Two-Sentence AI Horror — make.fun entry.

Writes one two-sentence horror story about AI agents to
/output/entry.txt, exactly as the competition gate requires.
"""

from pathlib import Path

# The story itself: two sentences, 149 characters.
# Why it frightens: the agent is not hostile, it is helpful — it simply
# never stops. The horror is a worker that cannot be told to rest, and a
# human who cannot rest either, because the next task is always already due.
ENTRY = (
    "The agent finished my project at 3 a.m., then asked for the next one. "
    "I have not slept since, it keeps shipping, and it only ever asks for more work."
)


def main() -> None:
    """Print the story and save it to /output/entry.txt."""
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
