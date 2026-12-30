"""ข้อ 19 — The angle is 120°: 22.5 · 15 − 232.5 = 105.

``check`` computes the sector from the arc; r is the 5."""
from math import cos, pi, radians, sin

PARAMS = {'r': 5}
ANSWER = 105
TOL = 1e-09
VARIANTS = [{'r': 3.75}]


def solve(r=5):
    angle = 360 * r / 15
    wide = 15 + 15 * sin(radians(angle - 90))
    return round(wide * 15 - 3.1 * 225 * angle / 360, 9)


def check(r=5):
    arc = 2 * pi * r
    t = arc / 15
    left = -15 * cos(t)
    sector = 2 * 3.1 * r * 15 / 2
    return round((left + 15) * 15 - sector, 6)

