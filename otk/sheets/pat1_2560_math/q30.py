"""ข้อ 30 — L is 4x + 3y − 8 = 0 and |−4a − 8|/5 = 48/5 gives a = 10. M is 4x − 3y + 40 = 0, at distance 40/5 = 8 from O.

``check`` works with areas of triangles in place of line equations."""
import math
from fractions import Fraction

PARAMS = {'A': (2, 0), 'B': (-4, 8), 'dist': Fraction(48, 5)}
ANSWER = 8
VARIANTS = [{'dist': 8}, {'B': (-1, 4), 'dist': 4}, {'A': (5, 0), 'B': (0, 12), 'dist': 12}]


def solve(A, B, dist):
    # A is on the x axis: the distance from C to L is AC · |sin| = AC · yB/AB
    a = dist * math.dist(A, B) / B[1] - A[0]
    return a * B[1] / math.hypot(B[0] + a, B[1])


def check(A, B, dist):
    twice = lambda P, Q, R: abs((Q[0] - P[0]) * (R[1] - P[1]) - (R[0] - P[0]) * (Q[1] - P[1]))
    lo, hi = 0.0, 1e4
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if twice(A, B, (-a, 0)) / math.dist(A, B) < dist else (lo, a)
    C = (-lo, 0)
    return twice(B, C, (0, 0)) / math.dist(B, C)
