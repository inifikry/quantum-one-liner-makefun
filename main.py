#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes exactly one funny line to /output/entry.txt.
Python standard library only, fully deterministic.
"""

import os

LINE = (
    "I tried to ghost someone, but we're entangled, "
    "so every time I ignore them, I feel ignored too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} out of range"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
