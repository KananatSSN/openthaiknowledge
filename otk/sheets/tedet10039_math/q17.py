"""ข้อ 17 — 18 : 16 = x : 40.

``check`` tries the height; w is the height of the water."""
from fractions import Fraction

PARAMS = {'w': 40}
ANSWER = 45
VARIANTS = [{'w': 48}]


def solve(w=40):
    return Fraction(18, 16) * w


def check(w=40):
    return next(x for x in range(1, 500) if 16 * x == 18 * w)

