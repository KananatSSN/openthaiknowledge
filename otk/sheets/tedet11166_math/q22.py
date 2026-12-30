"""ข้อ 22 — 28 sides.

``check`` counts the sides of the staircase; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 840}
ANSWER = 30
VARIANTS = [{'p': 980}]


def solve(p=840):
    return Fraction(p, 4 * 7)


def check(p=840):
    cells = {(x, y) for x in range(7) for y in range(x + 1)}
    sides = sum((x + a, y + b) not in cells for x, y in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return p / sides

