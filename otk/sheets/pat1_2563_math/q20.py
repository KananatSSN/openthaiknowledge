"""ข้อ 20 — L is the perpendicular bisector; the distance from (2, 0) is |PA² − PB²|/(2·AB) = 40/20 = 2.

``check`` walks along L from the midpoint to the point nearest (2, 0)."""
import math

PARAMS = {'A': (-1, -1), 'B': (7, 5), 'P': (2, 0)}
ANSWER = 2
TOL = 1e-7
VARIANTS = [{'P': (0, 0)}, {'B': (4, 11)}, {'A': (2, 3), 'B': (-6, 3), 'P': (5, 5)}]


def solve(A, B, P):
    return abs(math.dist(P, A) ** 2 - math.dist(P, B) ** 2) / (2 * math.dist(A, B))


def check(A, B, P):
    mx, my = (A[0] + B[0]) / 2, (A[1] + B[1]) / 2
    at = lambda t: (mx - (B[1] - A[1]) * t, my + (B[0] - A[0]) * t)
    assert abs(math.dist(at(0.7), A) - math.dist(at(0.7), B)) < 1e-9
    lo, hi = -10.0, 10.0
    for _ in range(200):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if math.dist(at(p), P) < math.dist(at(q), P) else (p, hi)
    return math.dist(at(lo), P)
