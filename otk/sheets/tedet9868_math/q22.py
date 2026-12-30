"""ข้อ 22 — Triangle CDE is equilateral and AE = AB.

``check`` uses the angles; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 90}
ANSWER = 15
VARIANTS = [{'p': 108}]


def solve(p=90):
    return Fraction(p, 6)


def check(p=90):
    # AB = 2: A = (1, √3), E = (3, √3), C = (4, 0)
    ce = ((4 - 3) ** 2 + 3) ** 0.5
    unit = p / (2 * (2 + 4))
    return ce * unit

