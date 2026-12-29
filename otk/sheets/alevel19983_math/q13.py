"""ข้อ 13 — 1/(k(50 − k)) = (1/50)(1/k + 1/(50 − k)), so the sum is (2/50)(a − 1) = (a − 1)/25.

The answer is the factor of a − 1. ``check`` adds the fractions."""
from fractions import Fraction

PARAMS = {'n': 48}
ANSWER = Fraction(1, 25)
VARIANTS = [{'n': 10}, {'n': 28}, {'n': 73}]


def solve(n=48):
    return Fraction(2, n + 2)


def check(n=48):
    a = sum(Fraction(1, i) for i in range(1, n + 1))
    return sum(Fraction(1, k * (n + 2 - k)) for k in range(2, n + 1)) / (a - 1)
