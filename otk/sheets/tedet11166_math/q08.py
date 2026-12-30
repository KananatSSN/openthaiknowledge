"""ข้อ 8 — 7/10 are 140 pages.

``check`` tries the number; n is the 140."""
from fractions import Fraction

PARAMS = {'n': 140}
ANSWER = 200
VARIANTS = [{'n': 210}]


def solve(n=140):
    return n / (Fraction(3, 10) + Fraction(4, 10))


def check(n=140):
    return next(x for x in range(10, 9999, 10) if x // 10 * 3 + x // 10 * 4 == n)

