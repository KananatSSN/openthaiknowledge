"""ข้อ 5 — 14.16 ÷ (0.75 − 0.2/0.8) = 14.16 ÷ 0.5 = 28.32.

The answer is the value. Decimals are in hundredths. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'a': 2584, 'b': 1168, 'c': 75, 'd': 20, 'e': 660, 'f': 580}
ANSWER = 28.32
VARIANTS = [{'a': 3000}, {'c': 100}, {'e': 700}]
TOL = 1e-9


def solve(a=2584, b=1168, c=75, d=20, e=660, f=580):
    v = Fraction(a - b, 100) / (Fraction(c, 100) - Fraction(d, 100) / Fraction(e - f, 100))
    return float(v)


def check(a=2584, b=1168, c=75, d=20, e=660, f=580):
    return (a / 100 - b / 100) / (c / 100 - (d / 100) / (e / 100 - f / 100))
