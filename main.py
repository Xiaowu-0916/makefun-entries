"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest to /output/entry.txt.

The idea: make the daily check-in streak visible on the passport
as a flame that grows day by day, and reward long streaks with
rarer badge frames. Loss aversion does the work -- skipping a day
is no longer invisible, it visibly shrinks something the user
has built.
"""

from pathlib import Path

# Why this sentence works: it ties the growth loop to something the
# user already owns (their passport) instead of asking them to do
# something new. A flame that grows is a small daily reward, and the
# 7/30/100-day badge frames turn a habit into a collection -- both
# push daily check-ins up, and every frame minted is another badge
# mint. The sting of a broken streak is the retention mechanic:
# people come back to protect what they have built, not just to earn
# something new.

ENTRY = (
    "Give every daily check-in a visible streak flame on the passport "
    "that grows each day and unlocks a rarer badge frame at 7, 30 and "
    "100 days, so missing a day visibly costs something."
)

OUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
