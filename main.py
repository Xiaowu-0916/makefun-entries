"""make.fun entry: Funniest "I'm Not a Robot" Proof Wins.

This program writes a single sentence to /output/entry.txt. The
sentence is the entry itself -- a very human confession about losing
an argument with a printer and then apologizing to it out loud.
"""

# Why this line works: arguing with a printer is a deeply human
# defeat -- twenty minutes lost to a machine that cannot hear you --
# and apologizing to it afterwards is the part no machine would ever
# do, because a machine never feels embarrassed about losing.
from pathlib import Path

ENTRY = "I once argued with a printer for twenty minutes, lost, and then apologized to it out loud, no machine would ever be that embarrassingly human."


def main() -> None:
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
