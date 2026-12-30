"""ข้อ 2 — 1/9, 1/8, 1/7, 1/6, 1/5, 2/9, 1/4, 2/7.

``check`` counts the smaller fractions; n is the place."""
from fractions import Fraction

PARAMS = {'n': 8}
ANSWER = 9
VARIANTS = [{'n': 7}]


def solve(n=8):
    x = sorted([Fraction(1, d) for d in range(2, 10)] + [Fraction(2, d) for d in (3, 5, 7, 9)])[n - 1]
    return x.numerator + x.denominator


def check(n=8):
    f = [(1, d) for d in range(2, 10)] + [(2, d) for d in (3, 5, 7, 9)]
    return next(a + b for a, b in f if sum(c * b < a * d for c, d in f) == n - 1)

