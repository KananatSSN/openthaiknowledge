"""ข้อ 12 — The radius is 18, and a sixth of 3 · 18² is lit.

``check`` uses the arc; c is the 108 cm."""
from fractions import Fraction

PARAMS = {'c': 108}
ANSWER = 162
VARIANTS = [{'c': 72}]


def solve(c=108):
    r = Fraction(c, 6)
    return 3 * r * r * Fraction(60, 360)


def check(c=108):
    arc = Fraction(c * 60, 360)
    radius = next(r for r in range(1, 1000) if 2 * r * 3 == c)
    return arc * radius / 2

