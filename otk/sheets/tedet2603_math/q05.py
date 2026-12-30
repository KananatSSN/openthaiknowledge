"""ข้อ 5 — Walls and roof without the floor: 2 · 36 + 2 · 30 + 2 · 50 = 232.

``check`` uses the pentagon with coordinates; n is the 10."""
from math import dist

PARAMS = {'n': 10}
ANSWER = 232
VARIANTS = [{'n': 12}]


def solve(n=10):
    return 2 * (8 * 3 + 8 * 3 // 2) + 2 * 3 * n + 2 * 5 * n


def check(n=10):
    p = [(0, 0), (8, 0), (8, 3), (4, 6), (0, 3)]
    ring = list(zip(p, p[1:] + p[:1]))
    front = abs(sum(s[0] * t[1] - s[1] * t[0] for s, t in ring)) / 2
    return 2 * front + n * sum(dist(s, t) for s, t in ring[1:])

