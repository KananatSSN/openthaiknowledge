"""ข้อ 25 — A quarter of the area and four times the length: 3 · 16.

``check`` computes with a concrete wire; d is the 2 of a/2."""
from math import pi

PARAMS = {'d': 2}
ANSWER = 48
VARIANTS = [{'d': 3}]


def solve(d=2):
    return 3 * d ** 4


def check(d=2):
    area, length = pi * 1.5 ** 2, 10.0
    k = 3 * area / length
    new = pi * (1.5 / d) ** 2
    return round(k * (area * length / new) / new, 6)

