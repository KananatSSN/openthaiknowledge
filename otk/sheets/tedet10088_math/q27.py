"""ข้อ 27 — The areas are 3 : 4.

``check`` computes both hexagons for a circle; s is the 45."""
from fractions import Fraction
from math import radians, sin, tan

PARAMS = {'s': 45}
ANSWER = 60
VARIANTS = [{'s': 36}]


def solve(s=45):
    return Fraction(4 * s, 3)


def check(s=45):
    # circle with the radius 1
    small = 6 * sin(radians(60)) / 2
    big = 6 * tan(radians(30))
    return round(s * big / small, 9)

