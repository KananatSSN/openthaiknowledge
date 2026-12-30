"""ข้อ 13 — 25 + 4 · (−5)/4.

``check`` solves for the reciprocals by trial; n is the number 2."""
from fractions import Fraction

PARAMS = {'n': 2}
ANSWER = 20
VARIANTS = [{'n': 1}]


def solve(n=2):
    x, y = -5, Fraction(1, n)
    return x * x + 4 * x * y * y


def check(n=2):
    x = next(k for k in range(-20, 0) if k * Fraction(-2, 10) == 1)
    y = next(Fraction(k, 100) for k in range(1, 101) if Fraction(k, 100) * n == 1)
    return x ** 2 + 4 * x * y ** 2

