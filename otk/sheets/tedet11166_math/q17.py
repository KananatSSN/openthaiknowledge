"""ข้อ 17 — 9 times the number is 84.15.

``check`` tries the digits; d is the difference in hundredths."""
from fractions import Fraction

PARAMS = {'d': 8415}
ANSWER = 935
VARIANTS = [{'d': 7515}]


def solve(d=8415):
    return Fraction(d, 9)


def check(d=8415):
    return next(x for x in range(100, 1000) if 10 * x - x == d)

