"""ข้อ 6 — The parts are 1 : 7 : 19.

``check`` computes the frustums with radii; c is the 57."""
from fractions import Fraction

PARAMS = {'c': 57}
ANSWER = 21
VARIANTS = [{'c': 95}]


def solve(c=57):
    return Fraction(c * 7, 19)


def check(c=57):
    def frustum(r, s):
        return r * r + r * s + s * s
    return c * Fraction(frustum(1, 2), frustum(2, 3))

