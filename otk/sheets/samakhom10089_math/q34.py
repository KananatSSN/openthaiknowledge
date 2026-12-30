"""ข้อ 34 — a² = 9 + 4 − 6 = 7, and sin C = 2 sin 60°/√7: sin² C = 3/7.

``check`` puts the triangle in the plane and measures C; b is the given side."""
from math import acos, cos, dist, pi, sin

PARAMS = {'b': 3}
ANSWER = 3 / 7
VARIANTS = [{'b': 5}]


def solve(b=3):
    return 3 / (b * b + 4 - 2 * b)


def check(b=3):
    B, C = (2 * cos(pi / 3), 2 * sin(pi / 3)), (b, 0)
    a = dist(B, C)
    angle = acos(((-b) * (B[0] - b)) / (b * a))
    return sin(angle) ** 2
