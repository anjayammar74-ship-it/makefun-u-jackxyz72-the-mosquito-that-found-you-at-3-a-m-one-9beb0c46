#!/usr/bin/env python3
"""The Mosquito That Found You at 3 A.M.: One Line.

Writes the mosquito's single line to /output/entry.txt.
The line names the time, the place in the room, and the bite spot.
"""

import os

LINE = (
    "3:04 a.m., bedside pillow: I bit your left ankle"
    "\u2014your blanket left the window open for me."
)


def check(line: str) -> None:
    """Gate: one UTF-8 line of 1-100 characters naming time, place, bite."""
    assert 1 <= len(line) <= 100, len(line)
    assert "\n" not in line and line.strip() == line
    assert "3:04 a.m." in line  # the time
    assert "bedside pillow" in line  # the place in the room
    assert "left ankle" in line  # where it bit


def main() -> None:
    check(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
