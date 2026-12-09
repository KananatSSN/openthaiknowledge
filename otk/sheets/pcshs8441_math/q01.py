"""ข้อ 1 — 2⅝ × 16/15 = 14/5, minus 11/20 is 9/4, plus ⅔ ÷ 8/9 = ¾: 3.

The answer is the value. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'m': (21, 8), 'k': (16, 15), 's': (11, 20), 'd': ((2, 3), (8, 9))}
ANSWER = 3
VARIANTS = [{'s': (1, 4)}, {'m': (23, 8)}, {'k': (8, 5)}]


def solve(m=(21, 8), k=(16, 15), s=(11, 20), d=((2, 3), (8, 9))):
    v = Fraction(*m) * Fraction(*k) - Fraction(*s) + Fraction(*d[0]) / Fraction(*d[1])
    return int(v) if v.denominator == 1 else float(v)


def check(m=(21, 8), k=(16, 15), s=(11, 20), d=((2, 3), (8, 9))):
    v = m[0] / m[1] * k[0] / k[1] - s[0] / s[1] + (d[0][0] / d[0][1]) / (d[1][0] / d[1][1])
    return int(round(v)) if abs(v - round(v)) < 1e-9 else round(v, 12)
