"""ข้อ 29 — 4/7 + 1/2 is 1/14 more than the whole, and that is 3 pupils.

``check`` tries the numbers; m is the 2 boys missing."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = 42
VARIANTS = [{'m': 3}]


def solve(m=2):
    return (m + 1) / (Fraction(4, 7) + Fraction(1, 2) - 1)


def check(m=2):
    return next(n for n in range(14, 1000, 14) if (4 * n // 7 - m) + (n // 2 - 1) == n)

