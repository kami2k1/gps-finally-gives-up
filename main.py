#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — make.fun entry.

Writes one line to /output/entry.txt: the thing a GPS says out loud at
the moment it finally stops trying to place you. The line is the whole
work. Nothing is built and nothing runs beyond this.

The line is the device speaking in its own flat, faintly passive-aggressive
voice, quietly blaming the driver and giving up on the trip — no stock
"recalculating", no signal-loss joke, no description of a device.
"""

import os

LINE = "You have been driving in circles for nine minutes. I have decided this is your home now."

# The gate allows 1 to 200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "GPS line fails the gate"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
