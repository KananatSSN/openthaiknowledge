"""ข้อ 14 — 15 medals: 5 and 10.

``check`` tries the silver ones; t is the sum."""
from fractions import Fraction

PARAMS = {'t': 26}
ANSWER = 10
VARIANTS = [{'t': 29}]


def solve(t=26):
    return 2 * Fraction(t - 11, 3)


def check(t=26):
    return next(2 * s for s in range(t) if 11 + s + 2 * s == t)

