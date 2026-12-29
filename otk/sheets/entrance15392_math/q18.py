"""ข้อ 18 — cos B = 1/√50, so sin(B/2) = √((1 − 1/√50)/2).

``check`` measures the angle B itself."""
from math import atan2, hypot, pi, sin, sqrt

PARAMS = {'cx': 3}
ANSWER = sqrt((sqrt(50) - 1) / (2 * sqrt(50)))
VARIANTS = [{'cx': 5}]


def solve(cx=3):
    c = ((1 - 4) * (cx - 4) + (2 - 3) * (5 - 3)) / (hypot(3, 1) * hypot(cx - 4, 2))
    return sqrt((1 - c) / 2)


def check(cx=3):
    t = abs(atan2(-1, -3) - atan2(2, cx - 4))
    return sin(min(t, 2 * pi - t) / 2)
