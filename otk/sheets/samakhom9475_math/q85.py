"""ข้อ 85 — tan⁴x = 1 − sec³x becomes s²(s + 2)(s − 1) = 0 for s = sec x: x = 0, 2π, 2π/3, 4π/3.

``check`` tests angles in steps of π/60; top is the end of the interval in units of π."""
from math import cos, pi, sin, tan

PARAMS = {'top': 2}
ANSWER = 4
VARIANTS = [{'top': 4}]


def solve(top=2):
    turns = top // 2
    return turns + 1 + 2 * turns


def check(top=2):
    count = 0
    for n in range(60 * top + 1):
        x = n * pi / 60
        if abs(cos(x)) > 1e-9 and abs(tan(x) ** 4 - cos(x) ** 2 - sin(x) ** 2 + 1 / cos(x) ** 3) < 1e-9:
            count += 1
    return count
