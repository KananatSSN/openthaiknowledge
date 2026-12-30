"""ข้อ 29 — 360, 180 and 120.

``check`` tries the first number; n is the number of times of SHEDY."""
from fractions import Fraction

PARAMS = {'n': 72}
ANSWER = 660
VARIANTS = [{'n': 60}]


def solve(n=72):
    first = 5 * n
    return first + Fraction(first, 2) + Fraction(first, 3)


def check(n=72):
    first = next(x for x in range(1, 9999) if x % 60 == 0 and x // 5 == n)
    return sum(first // k for k in (1, 2, 3))

