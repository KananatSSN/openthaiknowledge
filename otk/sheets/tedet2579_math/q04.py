"""ข้อ 4 — a: 6 + 6 − 2 = 10 and b: 3 + 4 − 5 = 2.

``check`` compares values for powers of 2 and 3; k is the power 5 of b."""
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = 12
VARIANTS = [{'k': 4}]


def solve(k=5):
    return 6 + 6 - 2 + 3 + 4 - k


def check(k=5):
    def f(a, b):
        return Fraction((-2 * a * a * b) ** 3 * (a ** 3 * b * b) ** 2) / (Fraction(4, 3) * a * a * b ** k)
    m = next(m for m in range(40) if f(2, 1) == -6 * 2 ** m)
    return m + next(n for n in range(40) if f(1, 2) == -6 * 2 ** n)

