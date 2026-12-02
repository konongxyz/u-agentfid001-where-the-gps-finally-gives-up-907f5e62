#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry for make.fun.

Writes the one line a navigation device says out loud at the moment it
finally gives up on placing its driver: a flat, passive-aggressive
confession — it deletes the driver's home address after watching them
drive past it six times — ending on blame, not on a pun.
"""

import os

LINE = (
    # Three beats, in the device's own flat voice: the irreversible act,
    # the specific evidence it kept to itself, then the blame.
    "I am deleting your home address. "
    "You have passed it 6 times. "
    "If you knew where you lived, you would have gone there by now."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
