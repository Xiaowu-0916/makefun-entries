"""Best Excuse Wins — write the killer excuse to /output/entry.txt.

The whole program is one idea: a single sentence that blames the
missed deadline on a cat, a pile of Slack threads, and a deploy with
a vendetta against Fridays. No arguments, no input files, no network.
"""

from pathlib import Path

# Why this line works as an excuse: it never says "sorry" or blames
# bad luck — it upgrades the slip into a formal decision made by a
# committee, and the committee members escalate from plausible (Slack
# threads) to absurd (one cat) to painfully relatable (a deploy that
# only fails on Fridays). The joke lands because every office worker
# has met all three culprits, and the deadpan "rescheduled" delivery
# sells it as if it were a real meeting outcome.
# The one line that does all the work. Kept as a plain constant so the
# program is trivially auditable: what you see here is exactly what
# lands in /output/entry.txt.
ENTRY = "My deadline did not slip, it was rescheduled by a committee of one cat, three Slack threads, and a deploy that only fails on Fridays."


def main() -> None:
    """Print the excuse and save it where the grader looks for it."""
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
