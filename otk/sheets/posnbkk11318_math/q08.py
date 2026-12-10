"""ข้อ 8 — 32 points, 8 on each side: C(32, 3) − 4·C(8, 3) = 4960 − 224 = 4736 triangles.

The answer is the count for k points per side. ``check`` places the points and tests collinearity."""

PARAMS = {'k': 8}
ANSWER = 4736
VARIANTS = [{'k': 3}, {'k': 5}, {'k': 6}]


def solve(k=8):
    from math import comb
    return comb(4 * k, 3) - 4 * comb(k, 3)


def check(k=8):
    from itertools import combinations
    n = k + 1
    pts = [(i, 0) for i in range(1, n)] + [(n, i) for i in range(1, n)] + [(i, n) for i in range(1, n)] + [(0, i) for i in range(1, n)]
    return sum(1 for P, Q, R in combinations(pts, 3) if (Q[0] - P[0]) * (R[1] - P[1]) != (Q[1] - P[1]) * (R[0] - P[0]))
