"""ข้อ 11 — Each perimeter is 1/√2 of the one before: 4(2 − √2)/(1 − 1/√2) = 8.

``check`` joins midpoints again and again; k scales the first side."""
from math import dist, sqrt

PARAMS = {'k': 1}
ANSWER = 8
VARIANTS = [{'k': 2}]


def solve(k=1):
    return 4 * k * (2 - sqrt(2)) / (1 - 1 / sqrt(2))


def check(k=1):
    s = k * (2 - sqrt(2))
    points, total = [(0, 0), (s, 0), (s, s), (0, s)], 0
    for _ in range(150):
        nxt = points[1:] + points[:1]
        total += sum(dist(p, q) for p, q in zip(points, nxt))
        points = [((p[0] + q[0]) / 2, (p[1] + q[1]) / 2) for p, q in zip(points, nxt)]
    return total
