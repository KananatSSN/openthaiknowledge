"""ข้อ 4 — 300 of 1,200.

``check`` tries the rate; p is the new price."""
from fractions import Fraction

PARAMS = {'p': 900}
ANSWER = 25
VARIANTS = [{'p': 960}]


def solve(p=900):
    return Fraction(1200 - p, 1200) * 100


def check(p=900):
    return next(r for r in range(100) if 1200 - 12 * r == p)

