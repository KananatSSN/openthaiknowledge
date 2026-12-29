"""ข้อ 16 — Each side is √3·r + 2r + √3·r = 6 + 6√3, so the perimeter is 18 + 18√3.

``check`` uses the inradius: that of the triangle of centres plus r."""
from math import sqrt

PARAMS = {'r': 3}
ANSWER = 18 + 18 * 3 ** 0.5
VARIANTS = [{'r': 2}]


def solve(r=3):
    return 3 * (2 * r + 2 * r * sqrt(3))


def check(r=3):
    inradius = 2 * r * sqrt(3) / 6 + r
    return 3 * (inradius * 6 / sqrt(3))
