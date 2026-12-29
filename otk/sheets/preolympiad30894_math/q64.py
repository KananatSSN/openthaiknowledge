"""ข้อ 64 — 2x + 3x = 180 gives x = 36.

Opposite angles px and qx. ``check`` uses arcs: the two arcs BD add to 360°."""
from fractions import Fraction

PARAMS = {'p': 2, 'q': 3}
ANSWER = 36
VARIANTS = [{'q': 7}, {'p': 4, 'q': 5}, {'p': 1, 'q': 3}]


def solve(p=2, q=3):
    return Fraction(180, p + q)


def check(p=2, q=3):
    return next(x for x in range(1, 180) if 2 * p * x + 2 * q * x == 360)
