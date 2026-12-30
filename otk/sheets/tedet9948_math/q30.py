"""ข้อ 30 — Reflecting P and T gives the line from (1, 7) to (13, −1), which meets DC at the height 1.

``check`` finds the shortest way by trying points; w is the width 5 of the land."""
from fractions import Fraction
from math import hypot

PARAMS = {'w': 5}
ANSWER = 4
VARIANTS = [{'w': 8}]


def solve(w=5):
    up = 2 * w - 3
    return w - (up - Fraction(up + 1, 12) * 9)


def check(w=5):
    # P = (1, 3), T = (7, 1); steps of 1/16 m, first R, then the best Q and S for it
    best = None
    for k in range(16 * w + 1):
        y = k / 16
        first = min(hypot(x / 16 - 1, w - 3) + hypot(10 - x / 16, w - y) for x in range(161))
        last = min(hypot(10 - x / 16, y) + hypot(x / 16 - 7, 1) for x in range(161))
        if best is None or first + last < best[0]:
            best = (first + last, w - y)
    return best[1]
