"""ข้อ 5 — the centre is (2, 3) and the line 3x + 4y − 15 = 0, so r = 3/5.

``P`` and ``Q`` are the points of the line. ``check`` looks for the nearest point of the line."""
import math
from fractions import Fraction

PARAMS = {'P': (1, 3), 'Q': (5, 0)}
ANSWER = Fraction(3, 5)
TOL = 1e-6
VARIANTS = [{'P': (0, 0), 'Q': (3, 4)}, {'P': (2, 8), 'Q': (14, 3)}, {'Q': (1, 7)}]


def solve(P, Q):
    # 9(x − 2)² + 4(y − 3)² = 36
    dx, dy = Q[0] - P[0], Q[1] - P[1]
    return abs(dx * (3 - P[1]) - dy * (2 - P[0])) / math.hypot(dx, dy)


def check(P, Q):
    d = lambda t: math.hypot(P[0] + t * (Q[0] - P[0]) - 2, P[1] + t * (Q[1] - P[1]) - 3)
    lo, hi = -50.0, 50.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (a, hi) if d(a) > d(b) else (lo, b)
    return d(lo)
