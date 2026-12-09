"""ข้อ 16 — 12, x, x + y arithmetic gives x = 12 + y; 12, x, xy geometric gives x² = 12xy, so x = 12y; then y = 12/11.

The answer is y. ``check`` searches fractions."""

from fractions import Fraction

PARAMS = {'a': 12}
ANSWER = 12 / 11
VARIANTS = [{'a': 6}, {'a': 20}, {'a': 2}]
TOL = 1e-12


def solve(a=12):
    return float(Fraction(a, a - 1))


def check(a=12):
    for q in range(1, 60):
        for p in range(1, 200):
            y = Fraction(p, q)
            x = (a + a + y) / 2 - y / 2 * 0
            x = a + y
            if 2 * x == a + x + y and x * x == a * x * y:
                return float(y)
    return None
