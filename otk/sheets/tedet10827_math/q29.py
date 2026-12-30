"""ข้อ 29 — ∠AOB = 100° and ∠COD = 70°, and half their sum is 85°.

``check`` crosses the roads with coordinates; a is the 40°."""
from fractions import Fraction
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 40}
ANSWER = 85
TOL = 1e-06
VARIANTS = [{'a': 50}]


def solve(a=40):
    angle = Fraction((180 - 2 * a) + (180 - 2 * 55), 2)
    return min(angle, 180 - angle)


def check(a=40):
    # the angles at the head office between neighbouring factories
    ab, bc, cd = 180 - 2 * a, 180 - 2 * 20, 180 - 2 * 55
    A, B, C, D = (rect(1, radians(v)) for v in (0, ab, ab + bc, ab + bc + cd))
    angle = degrees(abs(phase((C - A) / (D - B))))
    return round(min(angle, 180 - angle), 6)

