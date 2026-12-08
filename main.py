#!/usr/bin/env python3
"""Entry for make.fun bounty "Your Houseplant's One-Line Review of You".

Writes one line -- the review a houseplant would give its human caretaker,
in the plant's own voice -- to /output/entry.txt.

Deterministic and offline: the line is a fixed constant, stdlib only, no
input read, no randomness, no network. The program always writes the exact
same bytes.
"""

import os

ENTRY = "He only waters me when the app screams, and the app only screams because I'm dying."

def main() -> None:
    # The gate refuses anything outside 1..199 characters; fail loudly
    # here instead of shipping an entry the scorer would mark invalid.
    assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
