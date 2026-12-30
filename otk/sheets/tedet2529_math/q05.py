"""ข้อ 5 — 485 − 332 = 153 = 78 + 75.

``check`` tries the scores; d is the 3 points."""
from fractions import Fraction

PARAMS = {'d': 3}
ANSWER = 78
VARIANTS = [{'d': 7}]


def solve(d=3):
    return Fraction(485 - (80 + 82 + 84 + 86) + d, 2)


def check(d=3):
    return next(a for a in range(101) if a + 80 + 82 + (a - d) + 84 + 86 == 485)

