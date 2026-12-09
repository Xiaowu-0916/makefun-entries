"""One Instant Noodle Pack, One Genius Upgrade.

Writes the single best noodle upgrade line to /output/entry.txt.
The trick is deliberately tiny: one egg, swirled in off the heat,
so the broth turns silky instead of scrambling.
"""

from pathlib import Path

ENTRY = "Crack in one egg, swirl it through the broth off the heat, and the packet noodles turn into a silky restaurant ramen."
# Why this line wins: one egg is the cheapest upgrade a home cook already
# owns, "off the heat" is the one technique detail that keeps it silky
# instead of rubbery, and "restaurant ramen" names the payoff outright.


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
