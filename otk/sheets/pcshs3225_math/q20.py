"""ข้อ 2.5 — 2⁻³ − 3⁻² = 1/8 − 1/9 = 1/72, whose reciprocal is 72.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 2, 'm': 3, 'b': 3, 'n': 2}
ANSWER = 72
VARIANTS = [{'m': 2}, {'a': 3, 'm': 2, 'b': 2, 'n': 3}, {'n': 4}]


def solve(a=2, m=3, b=3, n=2):
    v = 1 / (Fraction(1, a ** m) - Fraction(1, b ** n))
    return int(v) if v.denominator == 1 else float(v)


def check(a=2, m=3, b=3, n=2):
    v = 1 / (a ** -m - b ** -n)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
