"""ข้อ 13 — The foot of the perpendicular from (−2, 3) to 3x − y + 4 = 0 has x = −2 + 15/10 = −1/2.

The line is y = mx + c. ``check`` intersects it with the perpendicular through the point."""
from fractions import Fraction

PARAMS = {'m': 3, 'c': 4, 'px': -2, 'py': 3}
ANSWER = Fraction(-1, 2)
VARIANTS = [{'m': 2}, {'px': 5, 'py': 1}, {'m': -1, 'c': 7}]


def solve(m=3, c=4, px=-2, py=3):
    return px - Fraction(m * (m * px - py + c), m * m + 1)


def check(m=3, c=4, px=-2, py=3):
    # mx + c = py − (x − px)/m
    return (py - c + Fraction(px, m)) / (m + Fraction(1, m))
