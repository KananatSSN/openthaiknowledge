"""ข้อ 17 — A = (−2, 2) lies on y = 2x + 6 (the perpendicular bisector) and 3x + y + 4 = 0. The lines 5x + 12y = 14 ± 26
have x-intercepts 40/5 and −12/5, whose sum is 5.6.

``check`` finds A by bisection along the line and the two parallels from their distance to A."""
import math
from fractions import Fraction

PARAMS = {'P': (-5, 6), 'Q': (3, 2), 'line': (3, 1, 4), 'direction': (5, 12), 'dist': 2}
ANSWER = Fraction(28, 5)
VARIANTS = [{'dist': 3}, {'P': (-1, 6)}, {'direction': (3, 4), 'line': (1, 1, -2)}]


def solve(P, Q, line, direction, dist):
    a, b, c = line
    d, e = 2 * (Q[0] - P[0]), 2 * (Q[1] - P[1])
    f = Q[0] ** 2 + Q[1] ** 2 - P[0] ** 2 - P[1] ** 2            # dx + ey = f
    den = a * e - b * d
    x, y = Fraction(-c * e - b * f, den), Fraction(a * f + c * d, den)
    return 2 * (direction[0] * x + direction[1] * y) / direction[0]


def check(P, Q, line, direction, dist):
    a, b, c = line
    at = lambda x: (x, (-c - a * x) / b)
    gap = lambda x: math.dist(at(x), P) - math.dist(at(x), Q)
    lo, hi = -100.0, 100.0
    assert gap(lo) * gap(hi) < 0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if gap(mid) * gap(lo) > 0 else (lo, mid)
    x, y = at(lo)
    u, v = direction
    n = math.hypot(u, v)
    cuts = []
    for s in (1, -1):
        px, py = x + s * dist * u / n, y + s * dist * v / n      # a point of the parallel
        cuts.append(px + py * v / u)
    return sum(cuts)
