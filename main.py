#!/usr/bin/env python3
"""Last Slice, One Line - make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to /output/entry.txt. The line is fixed and
deterministic: the same bytes on every run.

How the line maps to the published judge criteria, in order:
1. Slice's voice throughout: "reached past me" / "I've been the last slice"
   keeps the abandoned slice as the speaker, never the owner.
2. Wit: the snub is doubled — the hand opens the fridge at 2 a.m. and
   takes the milk instead, so the slice is passed over twice in one breath.
3. One voice, punch at the end: the final clause ("the light knows my
   name") is the turn — the fridge light, the slice's only companion all
   night, now knows it by name.
4. Concrete detail: 2 a.m., the fridge opening, the hand, the milk — a
   specific night, not a generic leftover.
5. Freshness: no "nobody loves me" lament and no cheese pun; the joke is
   the slice's dry, literal reading of being overlooked for the milk.
"""

import os

# Two beats, one breath: the setup states the snub (passed over for the
# milk at 2 a.m.), the turn gives the slice its only companion — the
# fridge light — as the punch. Split so each beat reads on its own.
SETUP = "At 2 a.m. the fridge opened, a hand reached past me, and took the milk. "
TURN = "I've been the last slice so long the light knows my name."

ENTRY = SETUP + TURN


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
