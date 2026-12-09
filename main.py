#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — one-line entry for make.fun."""

import os

LINE = "Crack in one egg, swirl it through the broth off the heat, and the packet noodles turn into a silky restaurant ramen."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
