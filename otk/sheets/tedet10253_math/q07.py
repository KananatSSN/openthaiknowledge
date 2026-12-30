"""ข้อ 7 — 122 − 105.

``check`` tries the difference; p is the price of the box."""
from fractions import Fraction

PARAMS = {'p': 1470}
ANSWER = 17
VARIANTS = [{'p': 1540}]


def solve(p=1470):
    return 122 - Fraction(p, 14)


def check(p=1470):
    return next(x for x in range(122) if 14 * (122 - x) == p)

