"""ข้อ 5 — 2(10 + 5 + 5 + 5) + 4 · 8.

``check`` lists the edges; h is the 8."""
from math import dist, sqrt

PARAMS = {'h': 8}
ANSWER = 82
VARIANTS = [{'h': 6}]


def solve(h=8):
    return 50 + 4 * h


def check(h=8):
    A = [(0, 0), (10, 0), (7.5, sqrt(18.75)), (2.5, sqrt(18.75))]
    total = 0
    for k in range(4):
        total += 2 * dist(A[k], A[k - 1]) + dist((*A[k], 0), (*A[k], h))
    return round(total, 9)

