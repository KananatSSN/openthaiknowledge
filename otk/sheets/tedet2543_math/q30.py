"""ข้อ 30 — Half circles with radius 20/3 cm and 10/3 cm: 10π cm.

``check`` adds small steps of the way; m is the length 10 cm in mm."""
from fractions import Fraction
from math import pi, sin

PARAMS = {'m': 100}
ANSWER = 314
TOL = 0.001
VARIANTS = [{'m': 200}]


def solve(m=100):
    return Fraction(314, 100) * m


def check(m=100):
    far, near = m * 2 / 3, m / 3
    n = 20000
    way = 0
    for radius in (far, near):
        way += n * 2 * radius * sin(pi / (2 * n))
    return round(way * 3.14 / pi, 4)
