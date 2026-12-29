"""ข้อ 8 — AC = 4 sin 54° = √5 + 1 and cos 36° = sin 54°, so AB·AC = (√5 + 1)²/2 = 3 + √5 ≈ 5.236.

``check`` uses the coordinates of the pentagon."""
from math import cos, pi, sin

PARAMS = {'side': 2}
ANSWER = 5236
VARIANTS = [{'side': 4}]


def solve(side=2):
    return round(1000 * (side / 2) ** 2 * (3 + 2.236))


def check(side=2):
    R = side / (2 * sin(pi / 5))
    A, B, C = [(R * cos(2 * pi * k / 5), R * sin(2 * pi * k / 5)) for k in range(3)]
    return round(1000 * sum((b - a) * (c - a) for a, b, c in zip(A, B, C)))
