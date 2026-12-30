"""ข้อ 3 — x/6 + x/12 + x/7 + 5 + x/2 + 4 = x.

``check`` tries every age; s is the 4 years after the death of the son."""
from fractions import Fraction

PARAMS = {'s': 4}
ANSWER = 84
VARIANTS = [{'s': 13}]


def solve(s=4):
    return (5 + s) / (1 - Fraction(1, 6) - Fraction(1, 12) - Fraction(1, 7) - Fraction(1, 2))


def check(s=4):
    return next(x for x in range(1, 1000) if 14 * x + 7 * x + 12 * x + 42 * x + 84 * (5 + s) == 84 * x)

