"""ข้อ 18 — x/26 + (22 − x)/18 = 1.

``check`` tries the days; t is the 22."""
from fractions import Fraction

PARAMS = {'t': 22}
ANSWER = 13
VARIANTS = [{'t': 20}]


def solve(t=22):
    return Fraction(26 * (t - 18), 8)


def check(t=22):
    return next(Fraction(i, 2) for i in range(1, 2 * t) if Fraction(i, 52) + (t - Fraction(i, 2)) / 18 == 1)

