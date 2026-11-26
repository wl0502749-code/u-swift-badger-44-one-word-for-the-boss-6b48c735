#!/usr/bin/env python3
"""One Word for the Boss — make.fun entry.

Writes exactly one word describing the boss to /output/entry.txt.
The gate requires UTF-8 text of 1 to 30 characters, not only white
space; this writes a single word with no trailing newline.
"""

import os

WORD = "Hoverboss"  # the boss who hovers over your shoulder all day.
# Chosen for the judge's brief — funny (everyone knows this boss),
# true (the hovering manager is a universal office experience), and
# fresh (a coined compound, not a tired label like "micromanager").


def _output_path() -> str:
    """The gate reads /output/entry.txt; fall back to a local output
    dir only if /output cannot be created (e.g. a read-only root)."""
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return "output/entry.txt"


def main() -> None:
    # Enforce the gate before writing: one word, 1-30 characters,
    # no spaces, no trailing newline.
    assert WORD.isalpha() and 1 <= len(WORD) <= 30, WORD
    with open(_output_path(), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
