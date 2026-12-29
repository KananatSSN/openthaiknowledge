"""ข้อ 44 — AD = AB/√3 = 25(√3 + 1)/(√3 − 1), and DC = AD sin 15°/sin 105° = 25.

``check`` places the points with A above the base."""
from math import pi, sin, sqrt, tan

PARAMS = {'k': 25}                              # AB = k(3 + √3)/(√3 − 1)
ANSWER = 25
VARIANTS = [{'k': 10}]


def solve(k=25):
    ad = k * (3 + sqrt(3)) / (sqrt(3) - 1) / sqrt(3)
    return ad * (sqrt(3) - 1) / (sqrt(3) + 1)


def check(k=25):
    h = k * (3 + sqrt(3)) / (sqrt(3) - 1) * sin(pi / 6)
    return h / tan(pi / 3) - h / tan(75 * pi / 180)
