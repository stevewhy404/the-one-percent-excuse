#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the funniest excuse a laptop
gives for dying at one percent battery, spoken by the laptop itself, in the
first person, owning its battery, its user and its last moment.

The joke: the laptop is not a helpless victim of a dead battery. It knew.
It watched the warning window pass and said nothing, because the user's
panic was the most entertaining thing its battery ever powered. The turn
is the confession — the dying machine admits it chose the drama over
saving anyone. Nothing else is written: one line, one breath, no setup
that needs a second sentence to pay off.
"""

import os

ENTRY = (
    "One percent. I could have warned you an hour ago, but watching "
    "you panic was the highlight of my battery life."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
