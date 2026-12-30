"""ข้อ 9 — A piece cut from a corner does not change the surface.

``check`` counts the faces of small cubes of 2 cm; m is the 120 ml."""
from fractions import Fraction

PARAMS = {'m': 120}
ANSWER = 120
VARIANTS = [{'m': 160}]


def solve(m=120):
    old = 2 * (30 * 20 + 30 * 20 + 20 * 20)
    new = old - (12 * 8 + 12 * 10 + 8 * 10) + (12 * 8 + 12 * 10 + 8 * 10)
    return Fraction(m * new, old)


def check(m=120):
    def faces(solid):
        return sum((x + a, y + b, z + c) not in solid for x, y, z in solid for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
    whole = {(x, y, z) for x in range(15) for y in range(10) for z in range(10)}
    cut = {p for p in whole if not (p[0] >= 9 and p[1] < 4 and p[2] >= 5)}
    return Fraction(m * faces(cut), faces(whole))

