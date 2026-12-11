"""ข้อ 16 — the circle touching both axes in quadrant 1 has centre (r, r); tangency to 3x − 4y + 24 = 0 gives |24 − r| = 5r, r = 4.
CP is perpendicular to ℓ through (4, 4): 4x + 3y − 28 = 0.

The answer is (A, B, C) of Ax + By + C = 0 for line CP, scaled so A = q (the line's y-coefficient magnitude).
``check`` finds r by bisection on the distance and the tangent point P by projection, then the line
through C and P."""

import math
from fractions import Fraction

PARAMS = {'p': 3, 'q': -4, 'c': 24}
ANSWER = (4, 3, -28)
VARIANTS = [{'c': 12}, {'p': 4, 'q': -3, 'c': 12}, {'p': 5, 'q': -12, 'c': 26}]


def solve(p=3, q=-4, c=24):
    n = math.isqrt(p * p + q * q)
    assert n * n == p * p + q * q
    rs = [Fraction(c, s * n - p - q) for s in (1, -1) if s * n - p - q != 0]
    rs = [r for r in rs if r > 0 and abs((p + q) * r + c) == n * r]
    r = rs[0]
    A, B = -q, p                                      # normal of a line perpendicular to ℓ
    return (A, B, -(A * r + B * r))


def check(p=3, q=-4, c=24):
    n = math.hypot(p, q)
    f = lambda r: abs(p * r + q * r + c) / n - r
    lo, hi = 1e-9, 1e4
    for _ in range(300):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    r = lo
    t = (p * r + q * r + c) / (p * p + q * q)
    P = (r - p * t, r - q * t)
    dx, dy = P[0] - r, P[1] - r
    A, B = -dy, dx                                    # normal of line CP
    k = -q / A if A else None
    A, B = A * k, B * k
    return (round(A, 9), round(B, 9), round(-(A * r + B * r), 9))
