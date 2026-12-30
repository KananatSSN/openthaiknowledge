"""ข้อ 22 — B is 12 cm and A 25.2 cm.

``check`` tries the depth; d is the difference in mm."""
from fractions import Fraction

PARAMS = {'d': 132}
ANSWER = 96
VARIANTS = [{'d': 165}]


def solve(d=132):
    # A = 21/8 of the depth, B = 5/4 of it
    return d / (Fraction(21, 8) - Fraction(5, 4))


def check(d=132):
    return next(h for h in range(1, 1000) if 21 * h - 10 * h == 8 * d)

