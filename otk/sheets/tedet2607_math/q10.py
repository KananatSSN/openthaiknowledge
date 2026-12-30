"""ข้อ 10 — The quadrilateral is one third of the triangle.

``check`` uses the coordinates of a concrete triangle; s is the 12."""
from fractions import Fraction

PARAMS = {'s': 12}
ANSWER = 36
VARIANTS = [{'s': 17}]


def solve(s=12):
    return 3 * s


def check(s=12):
    def area(p):
        return abs(sum(Fraction(a[0] * b[1] - a[1] * b[0]) for a, b in zip(p, p[1:] + p[:1]))) / 2
    A, B, C = (0, 6), (-3, 0), (9, 0)
    part = area([A, (Fraction(-3, 2), 3), (2, 2), (Fraction(9, 2), 3)])
    return s * area([A, B, C]) / part

