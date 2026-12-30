"""ข้อ 30 — 360 and twice 9.

``check`` goes around the fence corner by corner; r is the rope."""
from fractions import Fraction

PARAMS = {'r': 12}
ANSWER = 378
VARIANTS = [{'r': 15}]


def solve(r=12):
    return 3 * r * r * Fraction(300, 360) + 2 * 3 * (r - 9) ** 2 * Fraction(120, 360)


def check(r=12):
    area = 0
    for turn, free in ((120, r - 9), (300, r), (120, r - 9)):
        area += free * free * turn / 120
    return area
