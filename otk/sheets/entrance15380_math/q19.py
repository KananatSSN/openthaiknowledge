"""ข้อ 19 — 4(√3/2)(−2/√3) + (−1)(−1) = −3, over −1 − 1.

``check`` evaluates the angles in radians."""
from math import cos, pi, sin, tan

PARAMS = {'k': 4}
ANSWER = 1.5
VARIANTS = [{'k': 2}, {'k': 6}]


def solve(k=4):
    return (-k + 1) / -2


def check(k=4):
    top = k * sin(7 * pi / 3) / cos(7 * pi / 6) + tan(3 * pi / 4) / sin(3 * pi / 2)
    return round(top / (tan(7 * pi / 4) - 1), 12)
