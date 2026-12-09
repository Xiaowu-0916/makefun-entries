"""Write the one-sentence debugging rule to /output/entry.txt.

The rule is deliberately short: it forces the debugger to turn a vague
feeling about the bug into a single testable claim before touching code.
"""

# Why this rule works: a one-sentence explanation forces you to name the
# actual mechanism you believe is broken. If the sentence wobbles, hedges,
# or needs a second sentence, the "understanding" was only a guess wearing
# a confident tone -- and the next step is to reproduce the bug, not to
# keep patching around the favorite theory.

from pathlib import Path

ENTRY = "If you cannot explain the bug to a rubber duck in one sentence, you do not understand the bug, you just have a favorite theory."


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
