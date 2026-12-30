"""ข้อ 10 — 11 by 11 and 7 by 13.

``check`` walks around the shape; s is the area."""
from fractions import Fraction

PARAMS = {'s': 212}
ANSWER = 62
VARIANTS = [{'s': 219}]


def solve(s=212):
    h = Fraction(s - 11 * 11, 18 - 11)
    return 2 * (18 + h)


def check(s=212):
    h = next(h for h in range(12, 99) if 121 + 7 * h == s)
    return sum((11, 11, h - 11, 7, h, 7, 11))

