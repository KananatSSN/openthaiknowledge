"""ข้อ 13 — The octahedron has one sixth of the cube: 216/6 = 36.

``check`` adds the eight corner tetrahedra at the centre; a is the 6."""
from fractions import Fraction

PARAMS = {'a': 6}
ANSWER = 36
VARIANTS = [{'a': 12}]


def solve(a=6):
    return a ** 3 // 6


def check(a=6):
    h = Fraction(a, 2)
    return 8 * (h * h / 2) * h / 3

