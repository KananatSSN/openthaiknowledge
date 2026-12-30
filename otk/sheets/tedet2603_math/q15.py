"""ข้อ 15 — 4 days together do 2/3, so the younger one does 1/3 in 5 days: 15 days, and the older one needs 10.

``check`` tries the days; d is the 9."""
from fractions import Fraction

PARAMS = {'d': 9}
ANSWER = 10
VARIANTS = [{'d': 12}]


def solve(d=9):
    young = Fraction(1, 3) / (d - 4)
    return 1 / (Fraction(1, 6) - young)


def check(d=9):
    return next(p for p in range(7, 500) if Fraction(4, p) + d * (Fraction(1, 6) - Fraction(1, p)) == 1)

