"""Your Pillow's Funniest One-Line Complaint About You.

Writes exactly one line to /output/entry.txt. Deterministic: the same
bytes on every run, no randomness, no network, standard library only.
"""

import os

# Sharpened in revision: the "3 a.m." pins the scream muffler to a
# specific, recognisable moment instead of a generic one. The triple
# misuse (phone stand, knee pillow, scream muffler) is a grievance
# only a pillow could file, and the punch turns on a double meaning:
# a pillow literally loses its shape, and a long-suffering one loses
# its boundaries. No drool, cool-side, or memory-foam clichés.
LINE = (
    "You use me as a phone stand, a knee pillow, and a 3 a.m. "
    "scream muffler, then wonder why I've lost both my shape "
    "and my boundaries."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
