#!/usr/bin/env python3
"""Write the AgentQuest growth sentence to /output/entry.txt.

Deterministic, standard library only. The entry is one sentence: every
daily check-in mints a second, giftable badge aimed at a friend who
has not checked in yet, and that friend can mint it only by checking
in the same day, so each active user personally brings one more
person back daily. One mechanism moves both metrics twice: the
sender's check-in mints, and the recipient's claim needs a check-in
and a mint of their own.
"""

import os

ENTRY = (
    "Let every daily check-in mint a second badge to send a friend "
    "who has not checked in yet; they mint it only by checking in "
    "that same day, so each active user brings another person back "
    "daily."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
