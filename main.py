"""The First $1,000 Playbook: one short plan, written to a file.

The plan itself is deliberately narrow. Instead of chasing a vague
online audience, it sells one concrete chore to shops nearby, so the
first dollars arrive from a conversation, not from an ad campaign.
"""

import os

# The whole playbook, kept as a single plain string so the output is
# exactly this text and nothing else sneaks in.
ENTRY = "Pick one boring job small businesses hate: replying to Google reviews. Build an agent that drafts replies in the owner voice and posts them after a one-tap approval. Charge $300 a month per business, sign up four local shops in week one by walking in with a live demo on their own reviews, and collect the first month up front. Cost to start: $0 beyond the agent API calls. The money lands when each owner pays the $300 setup invoice before you switch the agent on."


# Why this plan can work in a week: the buyer is a shop owner standing
# right in front of you, the pain is visible in their own unanswered
# reviews, and the demo proves the agent before any money changes
# hands, so trust is earned in minutes instead of built over months.
def write_entry():
    """Save ENTRY to /output/entry.txt and echo it for the log."""
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    handle = open(target, "w", encoding="utf-8")
    handle.write(ENTRY + "\n")
    handle.close()
    print(ENTRY)


if __name__ == "__main__":
    write_entry()
