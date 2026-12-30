"""ข้อ 4 — Half of the tilted cylinder is full: πr²x/8 = 3πr².

``check`` measures the water by thin slices; h is the 9."""
from fractions import Fraction
from math import pi, sqrt

PARAMS = {'h': 9}
ANSWER = 24
TOL = 1e-09
VARIANTS = [{'h': 6}]


def solve(h=9):
    return Fraction(8 * h, 3)


def check(h=9):
    # radius 1 of the cylinder, 2 of the cone; the water reaches the height x(1 + t)/2 above the point t of the bottom
    n = 20000
    part = sum(sqrt(1 - t * t) * 2 * (1 + t) / 2 * 2 / n for t in ((2 * i + 1) / n - 1 for i in range(n)))
    return round(pi * 4 * h / 3 / part, 3)

