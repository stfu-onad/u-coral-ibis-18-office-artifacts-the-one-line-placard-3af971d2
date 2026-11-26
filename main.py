#!/usr/bin/env python3
"""Office Artifacts: The One-Line Placard Contest.

Writes one museum placard line — at most 180 characters — for an
ordinary office object treated as an ancient artifact, to
/output/entry.txt, for the make.fun bounty
u-coral-ibis-18-office-artifacts-the-one-line-placard-3af971d2.

The placard: a stapler, catalogued c. 2019, steel and plastic,
ritually jammed, donated by the Accounts Department whose priests
fed it daily and feared it always. Dry curator's voice, catalogue
details (date, material, donor) selling the joke in one line — the
reader is left picturing the stapler on their own desk as a relic.
"""

import os

PLACARD = (
    "Stapler, c. 2019. Steel and plastic, ritually jammed. Donated by "
    "the Accounts Department, whose priests fed it daily and feared it "
    "always."
)


def main():
    # Gate the sealed scorer enforces: 1-180 chars, a single line.
    line = PLACARD.strip()
    if not 1 <= len(line) <= 180:
        raise ValueError("placard must be 1-180 chars, got %d" % len(line))
    if "\n" in line:
        raise ValueError("placard must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
