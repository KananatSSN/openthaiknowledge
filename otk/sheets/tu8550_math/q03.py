"""ข้อ 3 — 1/x + 1/y = 1/27 and 1/y − 1/x = 1/81 give x = 81 and y = 40.5: 2y + x = 162.

The answer is 2y + x. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'p': 27, 'q': 81}
ANSWER = 162
VARIANTS = [{'q': 54}, {'p': 18}, {'p': 10, 'q': 30}]
TOL = 1e-6


def solve(p=27, q=81):
    iy = (Fraction(1, p) + Fraction(1, q)) / 2
    ix = (Fraction(1, p) - Fraction(1, q)) / 2
    v = 2 / iy + 1 / ix
    return int(v) if v.denominator == 1 else float(v)


def check(p=27, q=81):
    x = 2 / (1 / p - 1 / q)
    y = 2 / (1 / p + 1 / q)
    assert abs(x * y / (x + y) - p) < 1e-9 and abs(x * y / (x - y) - q) < 1e-9
    v = 2 * y + x
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
