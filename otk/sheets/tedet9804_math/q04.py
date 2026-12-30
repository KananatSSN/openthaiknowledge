"""ข้อ 4 — 40% of 80.

``check`` tries the lengths; h is the 80 cm."""
from fractions import Fraction

PARAMS = {'h': 80}
ANSWER = 32
VARIANTS = [{'h': 75}]


def solve(h=80):
    return Fraction(40, 100) * h


def check(h=80):
    return next(s for s in range(1, 1000) if 100 * s == 40 * h)

