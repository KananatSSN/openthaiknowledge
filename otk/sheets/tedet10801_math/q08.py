"""ข้อ 8 — Eight small sides.

``check`` tries the side; p is the length around."""
from fractions import Fraction

PARAMS = {'p': 80}
ANSWER = 10
VARIANTS = [{'p': 96}]


def solve(p=80):
    return Fraction(p, 4) / 2


def check(p=80):
    return next(x for x in range(1, 99) if 4 * (x + x) == p)

