"""ข้อ 1.34 — per kilogram the protein differs by 41 − 32 = 9 g, so 700 g differ by 6.3 g.

The answer is the difference in grams. ``check`` scales each vegetable."""

from fractions import Fraction

PARAMS = {'p1': 41, 'p2': 32, 'g': 700}
ANSWER = 6.3
VARIANTS = [{'g': 500}, {'p2': 30}, {'p1': 50, 'g': 300}]
TOL = 1e-9


def solve(p1=41, p2=32, g=700):
    return float(Fraction((p1 - p2) * g, 1000))


def check(p1=41, p2=32, g=700):
    return round(p1 * g / 1000 - p2 * g / 1000, 9)
