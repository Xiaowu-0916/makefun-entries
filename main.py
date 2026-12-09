"""One-line cat portrait, written out to /output/entry.txt.

The whole entry is a single sentence: a grey tabby, his kitchen
supervision rota, and his long-running feud with the vacuum cleaner.
"""

from pathlib import Path

ENTRY = "He is a grey tabby who answers to nothing, supervises every meal from the exact center of the kitchen, and has filed three formal complaints about the vacuum by sitting on it."

# Why this line works: it pins the cat down with three details no
# other cat could share at once -- the grey tabby coat, the exact
# center of the kitchen as his supervision post, and the vacuum
# protest staged by sitting on the machine itself. Each detail is
# a small observed behaviour, not a generic "cute cat" claim, so
# the humour comes from the cat's own stubborn logic.
TARGET = Path("/output/entry.txt")


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
