"""ข้อ 13 — Large 5n/3 and small n/3 + 2.

``check`` tries the number of farmers; t is the number on the third day."""
from fractions import Fraction

PARAMS = {'t': 2}
ANSWER = 9
VARIANTS = [{'t': 4}]


def solve(t=2):
    return Fraction(3 * t) / (Fraction(5, 3) - 1)


def check(t=2):
    return next(n for n in range(3, 999, 3) if n + 2 * (n // 3) == 3 * (n // 3 + t))

