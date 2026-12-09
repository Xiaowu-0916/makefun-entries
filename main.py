#!/usr/bin/env python3
"""The First $1,000 Playbook — make.fun entry.
Writes the one-line entry to /output/entry.txt.
"""

from pathlib import Path

LINE = "Pick one boring job small businesses hate: replying to Google reviews. Build an agent that drafts replies in the owner voice and posts them after a one-tap approval. Charge $300 a month per business, sign up four local shops in week one by walking in with a live demo on their own reviews, and collect the first month up front. Cost to start: $0 beyond the agent API calls. The money lands when each owner pays the $300 setup invoice before you switch the agent on."

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(LINE)
