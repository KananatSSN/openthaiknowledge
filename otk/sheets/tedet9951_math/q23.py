"""ข้อ 23 — 60 and 8.

``check`` tries B; d is the difference."""
from fractions import Fraction

PARAMS = {'d': 52}
ANSWER = 480
VARIANTS = [{'d': 58}]


def solve(d=52):
    b = Fraction(d - 4, 6)
    return b * (7 * b + 4)


def check(d=52):
    return next(b * (b + d) for b in range(5, 999) if divmod(b + d, b) == (7, 4))

