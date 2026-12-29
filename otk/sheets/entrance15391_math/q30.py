"""ข้อ 30 — |u + v|² + |u − v|² = 2(16 + 9), so |u − v|² = 14.

``check`` draws the vectors with the right angle between them."""
from math import acos, cos, hypot, sin, sqrt

PARAMS = {'s': 6}
ANSWER = sqrt(14)
VARIANTS = [{'s': 5}, {'s': 4}]


def solve(s=6):
    return sqrt(50 - s * s)


def check(s=6):
    t = acos((s * s - 25) / 24)
    return hypot(4 - 3 * cos(t), 3 * sin(t))
