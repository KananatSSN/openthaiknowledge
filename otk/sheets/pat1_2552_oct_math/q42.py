"""ข้อ 42 — f = x³/3 − x + C with 1/12 − ½ + C = 0, so C = 5/12 and f(1) = −¼.

1 is ``k`` in x² − k. ``check`` uses Simpson's rule, exact for a cubic."""
from fractions import Fraction

PARAMS = {'k': 1}
ANSWER = Fraction(1, 4)
VARIANTS = [{'k': 0}, {'k': 2}, {'k': 3}]


def solve(k):
    return abs(Fraction(1, 4) - Fraction(k, 2))


def check(k):
    g = lambda x: Fraction(x) ** 3 / 3 - k * x
    C = -(g(0) + 4 * g(Fraction(1, 2)) + g(1)) / 6
    return abs(g(1) + C)
