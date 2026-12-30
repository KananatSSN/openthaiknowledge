"""ข้อ 19 — 2 points for each of the other 8.

``check`` tries the number; t is the highest score."""
from fractions import Fraction

PARAMS = {'t': 76}
ANSWER = 9
VARIANTS = [{'t': 80}]


def solve(t=76):
    return Fraction(t - 58, 60 - 58)


def check(t=76):
    return next(n for n in range(2, 99) if 60 * n - t == 58 * (n - 1))

