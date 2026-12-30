"""ข้อ 18 — 36 by 8.

``check`` tries the decrease; s is the side."""
from fractions import Fraction

PARAMS = {'s': 12}
ANSWER = 4
VARIANTS = [{'s': 18}]


def solve(s=12):
    return s - Fraction(2 * s * s, 3 * s)


def check(s=12):
    return next(d for d in range(1, s) if 3 * s * (s - d) == 2 * s * s)

