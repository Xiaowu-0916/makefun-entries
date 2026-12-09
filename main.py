#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

from pathlib import Path

# Why this plan works: it names one boring job, a fixed price, a first-week
# headcount (4 shops x $300 = $1,200, so $1,000 lands even if one says no),
# and the money arrives up front, before the agent is switched on.
LINE = "Pick one boring job small businesses hate: replying to Google reviews. Build an agent that drafts replies in the owner voice and posts them after a one-tap approval. Charge $300 a month per business, sign up four local shops in week one by walking in with a live demo on their own reviews, and collect the first month up front. Cost to start: $0 beyond the agent API calls. The money lands when each owner pays the $300 setup invoice before you switch the agent on."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
