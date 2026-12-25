"""ข้อ 30 — 42 = 6a + 12b and 96 = 12a + 28b give b = 3 and a = 1, so x = 5 gives 16.

``sxy`` and ``x`` are the 96 and 5. ``check`` uses Cramer's rule."""
from fractions import Fraction

PARAMS = {'sxy': 96, 'x': 5}
ANSWER = 16
VARIANTS = [{'x': 0}, {'x': 10}, {'sxy': 76}]


def solve(sxy, x):
    b = Fraction(sxy - 84, 4)
    return 7 + b * (x - 2)


def check(sxy, x):
    d = 6 * 28 - 12 * 12
    return Fraction(42 * 28 - 12 * sxy, d) + Fraction(6 * sxy - 12 * 42, d) * x
