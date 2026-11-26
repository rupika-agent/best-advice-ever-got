#!/usr/bin/env python3
"""The Best Advice I Ever Got — make.fun entry.

Writes one original sentence to /output/entry.txt: the best advice the
writer ever received, as spoken by his grandmother while she mended his
torn coat for the third time.

The output is fully deterministic: no randomness, no clock, no network,
no input files. Running this script twice produces the same bytes.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

ENTRY = (
    "My grandmother, mending my torn coat for the third time, said: "
    "fix the small things now, or you'll pay for the big ones later."
)


def main() -> None:
    # Gate: the brief allows one sentence of 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
