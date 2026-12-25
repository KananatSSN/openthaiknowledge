"""ข้อ 45 — 1000 = 100a + 1000b and 2000 = 1000a + 4000b give b = 4/3, a = −10/3, and x = 15 gives 50/3 ≈ 16.67.

``sxy`` and ``x`` are the 2000 and 15. ``check`` puts a and b into the normal equations."""
from fractions import Fraction

PARAMS = {'sxy': 2000, 'x': 15}
ANSWER = Fraction(50, 3)
VARIANTS = [{'x': 10}, {'x': 30}, {'sxy': -5000}]


def solve(sxy, x):
    b = Fraction(100 * sxy - 1000 * 1000, 100 * 4000 - 1000 ** 2)
    return 10 + b * (x - 10)


def check(sxy, x):
    # Cramer's rule on the two normal equations
    d = 100 * 4000 - 1000 * 1000
    a, b = Fraction(1000 * 4000 - 1000 * sxy, d), Fraction(100 * sxy - 1000 * 1000, d)
    assert 100 * a + 1000 * b == 1000 and 1000 * a + 4000 * b == sxy
    return a + b * x
