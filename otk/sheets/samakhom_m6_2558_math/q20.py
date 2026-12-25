"""ข้อ 20 — the first condition makes a parallelogram and the second a rectangle; AC·BD = 3² − 1² = 8.

``ab`` and ``bc`` are the sides. ``check`` finds the angle at A of the parallelogram by bisection."""
import math

PARAMS = {'ab': 1, 'bc': 3}
ANSWER = 8
VARIANTS = [{'ab': 2}, {'ab': 4, 'bc': 4}, {'ab': 5, 'bc': 2}]


def solve(ab, bc):
    return bc * bc - ab * ab


def check(ab, bc):
    dot = lambda p, q: p[0] * q[0] + p[1] * q[1]

    def points(t):
        d = (bc * math.cos(t), bc * math.sin(t))
        return (0, 0), (ab, 0), (ab + d[0], d[1]), d

    def gap(t):
        A, B, C, D = points(t)
        X = (0.4 * C[0] + 0.1 * D[0], 0.5 * C[1])
        to = lambda P: (P[0] - X[0], P[1] - X[1])
        return dot(to(A), to(C)) - dot(to(B), to(D))
    lo, hi = 0.1, 3.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if gap(t) * gap(0.1) > 0 else (lo, t)
    A, B, C, D = points(lo)
    return dot(C, (D[0] - B[0], D[1] - B[1]))
