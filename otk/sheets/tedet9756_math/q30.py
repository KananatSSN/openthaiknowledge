"""ข้อ 30 — Sectors of 45° with the radii 45, 39, …, 3.

``check`` winds the thread around the corners; w is the length 45."""
from fractions import Fraction
from math import pi

PARAMS = {'w': 45}
ANSWER = 765
VARIANTS = [{'w': 41}]


def solve(w=45):
    return Fraction(sum(r * r for r in range(w, 0, -6)), 8)


def check(w=45):
    area = 0.0
    length, way = w, pi                          # the thread points to the left
    while length > 0:
        side = way + pi / 4                      # the next side of the octagon
        steps = 200
        area += sum(length * length / 2 * (side - way) / steps for _ in range(steps))
        length, way = length - 6, side
    return round(area / pi, 6)
