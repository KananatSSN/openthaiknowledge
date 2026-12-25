"""ข้อ 19 — √(x² − x) − x → −½, so the limit is 3/2.

The root is √(x(x − b)) and the constant ``c``. ``check`` uses whole-number roots at a large x."""
from fractions import Fraction
from math import isqrt

PARAMS = {'b': 1, 'c': 2}
ANSWER = Fraction(3, 2)
TOL = 1e-6
VARIANTS = [{'b': 4}, {'b': -3}, {'b': 5, 'c': 0}]


def solve(b, c):
    return c - Fraction(b, 2)


def check(b, c):
    x, scale = 10 ** 9, 10 ** 12
    return (isqrt(x * (x - b) * scale * scale) - x * scale) / scale + c
