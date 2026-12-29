"""ข้อ 21 — AB² = 4 + 1 − 4 cos 22.5°, and cos 22.5° = √(2 + √2)/2.

``check`` places the points."""
from math import cos, hypot, pi, sin, sqrt

PARAMS = {'deg': 22.5}
ANSWER = sqrt(5 - 2 * sqrt(2 + sqrt(2)))
VARIANTS = [{'deg': 45}]


def solve(deg=22.5):
    return sqrt(5 - 2 * sqrt(2 + 2 * cos(2 * deg * pi / 180)))


def check(deg=22.5):
    t = deg * pi / 180
    return hypot(2 * sin(t), 2 * cos(t) - 1)
