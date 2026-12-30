"""ข้อ 30 — a + d = 13 and a − d = 7.

``check`` tries the numbers; s is the number of models under 5.5 inches."""
from fractions import Fraction

PARAMS = {'s': 67}
ANSWER = 10
VARIANTS = [{'s': 65}]


def solve(s=67):
    return Fraction(13 + s - 60, 2)


def check(s=67):
    return next(a for a in range(14) for d in range(14) if a + d == 13 and s - a == 60 - d)
