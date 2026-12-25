"""ข้อ 6 — centre (−1, 2), r = 2√5; A is √5 away in the direction (2, 1), so P = (3, 4) and the distance is |12 − 12 − 15|/5 = 3.

``A`` is the point. ``check`` turns a point round the circle."""
import math

PARAMS = {'A': (1, 3)}
ANSWER = 3
TOL = 1e-6
VARIANTS = [{'A': (0, 4)}, {'A': (-3, 1)}, {'A': (9, 7)}]


def solve(A):
    dx, dy = A[0] + 1, A[1] - 2
    k = math.sqrt(20 / (dx * dx + dy * dy))
    x, y = -1 + k * dx, 2 + k * dy
    return abs(3 * y - 4 * x - 15) / 5


def check(A):
    P = lambda t: (-1 + math.sqrt(20) * math.cos(t), 2 + math.sqrt(20) * math.sin(t))
    far = lambda t: math.dist(P(t), A)
    best = min((k * math.pi / 180 for k in range(360)), key=far)
    lo, hi = best - 0.02, best + 0.02
    for _ in range(100):
        p, q = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, q) if far(p) < far(q) else (p, hi)
    x, y = P(lo)
    # distance to the line through (0, 5) and (3, 9)
    return abs(3 * (y - 5) - 4 * x) / math.dist((0, 5), (3, 9))
