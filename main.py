#!/usr/bin/env python3
"""Friday Force-Push Excuses — one line, peer-reviewed by subagents.

Writes the entry line to /output/entry.txt and prints it to stdout.
"""

import os

# Final line, winner of a 28-candidate pairwise tournament (see
# dev/candidates.md in the working copy). Polished in revision: the
# colon turns the three beats — all me / all unanimous / no weekends —
# into a drumroll instead of a subordinate clause.
ENTRY = (
    "Sorry — I force-pushed main on Friday, peer-reviewed by three "
    "subagents: all me, all unanimous, and none of us work weekends."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
