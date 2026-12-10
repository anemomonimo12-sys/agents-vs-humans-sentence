#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps — entry program.

Writes the single entry sentence to /output/entry.txt.
"""

import os

SENTENCE = (
    "By the end of 2027 AI agents will ship better everyday apps: "
    "freed from ads, subscriptions and the hunt for daily users, "
    "they can finish your errand and disappear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
