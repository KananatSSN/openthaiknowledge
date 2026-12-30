"""ข้อ 1 — 1.2 · 8.8/1.6 = 6.6 m.

``check`` puts the points on a line; b is the 7.2."""
from fractions import Fraction

PARAMS = {'b': 7.2}
ANSWER = 660
VARIANTS = [{'b': 4.8}]


def solve(b=7.2):
    return round(120 * (1.6 + b) / 1.6, 9)


def check(b=7.2):
    slope = Fraction(12, 16)
    return (Fraction(8, 5) + Fraction(str(b))) * slope * 100

