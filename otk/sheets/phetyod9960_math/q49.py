"""ข้อ 49 — g(1/2) = 25/12, so f is taken at 2/2 = 1: f(1) = −7 for every n, and −7 · −7 = 49.

``check`` computes with several n."""
from fractions import Fraction

PARAMS = {'c': 7}
ANSWER = 49
VARIANTS = [{'c': 5}]


def solve(c=7):
    return -7 * (1 - 2 + 1 - c)


def check(c=7):
    h = Fraction(1, 2)
    x = 2 / ((h ** 3 + 3) / (h + 1) - Fraction(1, 12))
    values = {-7 * (x ** n - 2 * x ** (n - 1) + x - c) for n in range(2, 9)}
    assert len(values) == 1
    return values.pop()
