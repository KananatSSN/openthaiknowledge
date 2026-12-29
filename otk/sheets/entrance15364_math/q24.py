"""ข้อ 24 — the three vectors add to zero, so a² + b² + c² + 2(…) = 0.

``check`` works the dot products out for a triangle of the right size."""
from math import sqrt

PARAMS = {'square': 13}
ANSWER = -1.8027756377319946
VARIANTS = [{'square': 9}, {'square': 20}]


def solve(square=13):
    return -sqrt(square) / 2


def check(square=13):
    A, B, C = (0.0, 0.0), (4.0, 0.0), (1.0, 3.0)
    sides = [(q[0] - p[0], q[1] - p[1]) for p, q in ((A, B), (B, C), (C, A))]
    scale = sqrt(square) / sum(x * x + y * y for x, y in sides)     # squares of lengths scale by this
    return scale * sum(p[0] * q[0] + p[1] * q[1] for p, q in zip(sides, sides[1:] + sides[:1]))
