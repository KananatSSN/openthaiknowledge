"""ข้อ 6 — The chord is r from the centre of the big circle, so R² − r² = 6² and the shaded area is 36π.

``check`` tries a few small circles; ab is the chord and the answer is the number before π."""
from math import hypot

PARAMS = {'ab': 12}
ANSWER = 36
TOL = 1e-6
VARIANTS = [{'ab': 20}]


def solve(ab=12):
    return ab * ab / 4


def check(ab=12):
    areas = []
    for r in (1.0, 2.5, 4.0):
        big = hypot(r, ab / 2)
        areas.append(big * big - r * r)
    assert max(areas) - min(areas) < 1e-9
    return areas[0]

