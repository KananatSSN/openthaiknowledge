"""ข้อ 6 — b = a²: the points (1, 1) and (2, 4).

``check`` tests all pairs; n is the 8, and k a factor before a."""
from math import dist

PARAMS = {'n': 8, 'k': 1}
ANSWER = 10
VARIANTS = [{'n': 20, 'k': 2}]


def solve(n=8, k=1):
    pts = [(a, k * k * a * a) for a in range(1, n) if k * k * a * a < n]
    return min((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in zip(pts, pts[1:]))


def check(n=8, k=1):
    pts = [(a, b) for a in range(1, n) for b in range(1, n) if (2 * k * a) ** 2 == 4 * b]
    return min(round(dist(p, r) ** 2) for p in pts for r in pts if p != r)

