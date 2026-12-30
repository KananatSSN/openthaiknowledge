"""ข้อ 8 — 38 ÷ 19/50.

``check`` tries the weight; w is the weight on Mercury."""
from fractions import Fraction

PARAMS = {'w': 38}
ANSWER = 100
VARIANTS = [{'w': 57}]


def solve(w=38):
    return w / Fraction(19, 50)


def check(w=38):
    return next(x for x in range(1, 999) if 19 * x == 50 * w)

