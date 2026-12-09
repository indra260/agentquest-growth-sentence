#!/usr/bin/env python3
"""Write the AgentQuest growth sentence to /output/entry.txt.

Deterministic, standard library only. The entry is one sentence: a
date-stamped badge released daily, unlocked by that day's check-in and
expiring at midnight, so collectors check in and mint daily rather
than leave a permanent gap in their profile set.
"""

import os

ENTRY = (
    "Release one date-stamped badge a day that unlocks only with that "
    "day's check-in and expires at midnight, so collectors check in and "
    "mint daily rather than leave a permanent gap in their profile "
    "collection."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
