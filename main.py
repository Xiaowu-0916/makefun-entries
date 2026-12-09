#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — one-line entry for make.fun."""

import os

# One egg, swirled in off the heat, is the whole upgrade: it thickens the
# broth into a silky, restaurant-style ramen without any extra shopping,
# and the residual heat cooks it gently instead of turning it rubbery.
LINE = "Crack in one egg, swirl it through the broth off the heat, and the packet noodles turn into a silky restaurant ramen."


def write_entry(path: str, line: str) -> None:
    """Write the entry line (plus a trailing newline) as UTF-8 text."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt", LINE)
    print(LINE)


if __name__ == "__main__":
    main()
