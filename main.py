#!/usr/bin/env python3
"""Last Slice, One Line - make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to /output/entry.txt. The line is fixed and
deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "At 2 a.m. the fridge opened, a hand reached past me, and took the milk. "
    "I've been the last slice so long the light knows my name."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
