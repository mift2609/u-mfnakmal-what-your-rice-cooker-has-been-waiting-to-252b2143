#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line in the voice of a rice cooker -- the appliance that
has watched the kitchen for years and finally gets to speak -- to
/output/entry.txt. Stdlib only, deterministic.
"""

import os

# The line is a constant on purpose: the entry is one fixed voice,
# judged as written, so the program must be deterministic.
LINE = "Click. Twenty years of perfect rice, yet you still lift my lid to peek. I am a professional, not a magic box. Respect the click."


def main() -> None:
    if not LINE.strip():
        raise SystemExit("entry line must not be empty")
    if len(LINE) > 140:
        raise SystemExit(f"entry line is {len(LINE)} chars, over the 140-char cap")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
