#!/usr/bin/env python3
"""Entry for the make.fun bounty "Funniest One-Line Excuse for Being Late".

Writes the one-line excuse (at most 200 characters) to output/entry.txt.
"""

import os

ENTRY_TEXT = (
    "My alarm, my calendar and my cat held a meeting this morning and "
    "voted 3-0 that I stay in bed. I lost, and then the bus drove straight "
    "past me out of solidarity."
)

# The bounty requires one line of at most 200 characters.
MAX_LENGTH = 200


def main() -> None:
    if len(ENTRY_TEXT) > MAX_LENGTH or "\n" in ENTRY_TEXT:
        raise ValueError("Entry text must be a single line of at most 200 characters.")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
