"""ข้อ 22 — The balls take 5 · 36π = 180π, that is 7.2 cm of the height.

``check`` computes the volume of the water; n is the number of balls."""
from math import pi

PARAMS = {'n': 5}
ANSWER = 22.8
TOL = 1e-09
VARIANTS = [{'n': 4}]


def solve(n=5):
    return (30 * 25 - 36 * n) / 25


def check(n=5):
    water = pi * 5 ** 2 * 30 - n * pi * 6 ** 3 / 6
    return round(water / (pi * 25), 9)

