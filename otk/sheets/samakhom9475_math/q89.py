"""ข้อ 89 — The foci (1, 1 ± √5) are 2√5 apart on x = 1, and A is 1 away from that line: area √5.

``check`` finds the foci from the constant sum and uses the determinant; ax is the x-coordinate of A."""
from math import cos, dist, sin, sqrt

PARAMS = {'ax': 2}
ANSWER = 5 ** 0.5
VARIANTS = [{'ax': 4}]


def solve(ax=2):
    return sqrt(9 - 4) * abs(ax - 1)


def check(ax=2):
    pts = [(1 + 2 * cos(t), 1 + 3 * sin(t)) for t in (0.1, 0.8, 1.5, 2.6)]

    def spread(c):
        sums = [dist(p, (1, 1 + c)) + dist(p, (1, 1 - c)) for p in pts]
        return sums[0] - sums[2]
    lo, hi = 0.1, 2.9
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if spread(lo) * spread(c) > 0 else (lo, c)
    P, Q, A = (1, 1 + lo), (1, 1 - lo), (ax, 5)
    return abs((Q[0] - P[0]) * (A[1] - P[1]) - (Q[1] - P[1]) * (A[0] - P[0])) / 2
