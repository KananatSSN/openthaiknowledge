"""ข้อ 23 — 90 seams.

``check`` uses the corners of the ball; s is the length of a side."""
from fractions import Fraction

PARAMS = {'s': 8}
ANSWER = 720
VARIANTS = [{'s': 9}]


def solve(s=8):
    return Fraction(12 * 5 + 20 * 6, 2) * s


def check(s=8):
    # three pieces meet at every corner, so there are 60 corners with 3 seams each
    corners = (12 * 5 + 20 * 6) // 3
    assert corners - corners * 3 // 2 + 32 == 2
    return corners * 3 // 2 * s

