"""ข้อ 8 — an ellipse is symmetric about its centre lines, so (4, 0) reflects in (1, −2) to (−2, −4).

2a = 8 is the sum of focal distances. ``solve`` finds b² from the point; ``check`` finds the focal distance c by
bisection and measures the sum of distances from each option."""
import math
from fractions import Fraction

PARAMS = {'centre': (1, -2), 'point': (4, 0), 'total': 8, 'options': ((4, 2), (2, 4), (2, -4), (-2, -4), (4, -2))}
ANSWER = (-2, -4)
VARIANTS = [{'options': ((4, 2), (-2, 0), (0, 0))}, {'point': (3, -1), 'options': ((3, -3), (1, 3), (2, 0))},
            {'centre': (0, 0), 'point': (3, 2), 'total': 10, 'options': ((2, 3), (-3, 2), (5, 1))}]


def solve(centre, point, total, options):
    h, k = centre
    a2 = Fraction(total, 2) ** 2
    b2 = (point[1] - k) ** 2 / (1 - (point[0] - h) ** 2 / a2)
    hit = [p for p in options if (p[0] - h) ** 2 / a2 + (p[1] - k) ** 2 / b2 == 1]
    return hit[0] if len(hit) == 1 else None


def check(centre, point, total, options):
    h, k = centre
    far = lambda p, c: math.dist(p, (h - c, k)) + math.dist(p, (h + c, k))
    lo, hi = 0.0, total / 2
    for _ in range(80):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if far(point, c) < total else (lo, c)
    hit = [p for p in options if abs(far(p, lo) - total) < 1e-9]
    return hit[0] if len(hit) == 1 else None
