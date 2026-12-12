#!/usr/bin/env python3
"""Write one loading screen tip for surviving everyday adult life."""

import os
import sys

ENTRY = (
    "Tip: Guard every orphaned Tupperware lid; its base respawns "
    "in the cupboard the morning after you finally bin it."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 160 or len(ENTRY.split()) > 25:
        raise SystemExit(
            "The lid drawer overflowed: this tip broke its size limits."
        )
    destination = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
