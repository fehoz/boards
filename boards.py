#!/usr/bin/env python3
"""boards: deck boards needed to cover a deck."""
import sys
from math import ceil


def calc(a, b, c):
    """Arguments: deck_width_cm, board_width_cm, gap_mm."""
    return ceil(a/(b+c/10))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: boards.py deck_width_cm board_width_cm gap_mm")
    values = [float(x) for x in sys.argv[1:]]
    print(calc(*values), "boards")
