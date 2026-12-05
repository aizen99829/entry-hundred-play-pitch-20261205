#!/usr/bin/env python3
"""TIDEKEEPER - a four-line pitch for The Hundred-Play Pitch Jam.

The program prints the pitch and writes it to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Standard library only.
"""

import os
import sys

PITCH = [
    "TIDEKEEPER",
    "You are the last lighthouse keeper on a sea that redraws its coastline every night, and every ship you guide home leaves a letter in your logbook.",
    "In the first thirty seconds you crank the lamp to life, read a ship's distress code blinking through the fog, and swing the beam toward the one safe channel between the rocks.",
    "Each run the sea deals a fresh coastline from a deck of sixty coast cards, so the safe channel, the wrecks, and the ships calling for your light are never in the same place twice.",
]


def main():
    text = "\n".join(PITCH) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
