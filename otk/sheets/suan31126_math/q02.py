"""ข้อ 2 — inside the brackets 32 ÷ 16 − 16 ÷ 8 = 0, so the bracket is 8 − 6 = 2; (114 + 144)/86 = 3.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 114, 'b': 72, 'd': 86}
ANSWER = 3
VARIANTS = [{'a': 28}, {'b': 29}, {'d': 129}]


def solve(a=114, b=72, d=86):
    v = Fraction(a + b * (8 + 6 * (Fraction(32, 16) - Fraction(16, 8)) - 2 * 3), d)
    return int(v) if v.denominator == 1 else float(v)


def check(a=114, b=72, d=86):
    v = (a + b * (8 + 6 * (32 / 16 - 16 / 8) - 2 * 3)) / d
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
