"""ข้อ 17 — CD = (2CA + 3CB)/5 = (12, 5)/5.

``check`` walks from A towards B until the lengths are in the ratio."""
from math import hypot

PARAMS = {'r': (3, 2)}
ANSWER = 2.6
VARIANTS = [{'r': (2, 3)}, {'r': (1, 1)}]


def solve(r=(3, 2)):
    p, q = r
    return hypot(q * 3 + p * 2, -2 * q + 3 * p) / (p + q)


def check(r=(3, 2)):
    A, B, lo, hi = (3, -2), (2, 3), 0.0, 1.0
    for _ in range(100):
        t = (lo + hi) / 2
        D = A[0] + t * (B[0] - A[0]), A[1] + t * (B[1] - A[1])
        ad, db = hypot(D[0] - A[0], D[1] - A[1]), hypot(D[0] - B[0], D[1] - B[1])
        lo, hi = (t, hi) if ad * r[1] < db * r[0] else (lo, t)
    return hypot(*D)
