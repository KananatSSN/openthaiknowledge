"""ข้อ 29 — The triangle ABC with 120°, 15°, 45° and DB = 2BC: 75°.

``check`` uses the law of sines; k is the 2."""
from cmath import phase, rect
from math import acos, cos, degrees, radians, sin, sqrt

PARAMS = {'k': 2}
ANSWER = 75
TOL = 1e-06
VARIANTS = [{'k': 1}]


def solve(k=2):
    # B = 0, C = 1, D = -k; A on the ray with 120 degrees
    A = rect(sin(radians(45)) / sin(radians(15)), radians(120))
    return round(degrees(phase(A + k)), 6)


def check(k=2):
    ab = sin(radians(45)) / sin(radians(15))
    ad = sqrt(ab * ab + k * k - 2 * ab * k * cos(radians(60)))
    return round(degrees(acos((ad * ad + k * k - ab * ab) / (2 * ad * k))), 6)

