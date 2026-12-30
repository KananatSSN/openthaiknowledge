"""ข้อ 18 — AD and BC meet in a point X with ABX equilateral: CX = 2, DX = 1, CD = √3, AD = 2; the perimeter is 6 + √3.

``check`` finds D as the foot of the perpendicular; ab is AB."""
from math import hypot, sqrt

PARAMS = {'ab': 3}
ANSWER = 6 + sqrt(3)
TOL = 1e-9
VARIANTS = [{'ab': 5}]


def solve(ab=3):
    cx = ab - 1
    return ab + 1 + cx * sqrt(3) / 2 + ab - cx / 2


def check(ab=3):
    u = (0.5, sqrt(3) / 2)
    c = (ab - 0.5, sqrt(3) / 2)
    ad = c[0] * u[0] + c[1] * u[1]
    return ab + 1 + hypot(c[0] - ad * u[0], c[1] - ad * u[1]) + ad

