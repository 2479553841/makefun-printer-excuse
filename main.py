#!/usr/bin/env python3
"""The Printer Excuse Open (make.fun) — program/v1 entry.

Writes one excuse line to /output/entry.txt: the funniest excuse for
why the printer never works exactly when you need it most.
"""

import os

EXCUSE = (
    "The printer worked fine all week, then it saw the deadline "
    "and got stage fright \u2014 it has never performed under pressure."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)
    # The grader reads the output as another user: leave it world-readable.
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
