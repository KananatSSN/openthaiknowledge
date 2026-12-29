"""ข้อ 4 — u is along (2, 1), and cos = 5/(√5 · √10).

``check`` measures the directions of the two vectors."""
from math import acos, atan2, pi, sqrt

PARAMS = {'w': (3, -1), 'v': (-1, 2)}
ANSWER = 45
VARIANTS = [{'w': (2, 0)}, {'w': (1, -2)}]


def solve(w=(3, -1), v=(-1, 2)):
    u = v[1], -v[0]
    c = (u[0] * w[0] + u[1] * w[1]) / sqrt((u[0] ** 2 + u[1] ** 2) * (w[0] ** 2 + w[1] ** 2))
    return acos(c) * 180 / pi


def check(w=(3, -1), v=(-1, 2)):
    return abs(atan2(v[1], v[0]) - pi / 2 - atan2(w[1], w[0])) * 180 / pi
