"""ข้อ 15 — (u − 2v)·(4u + v) = 4 − 7 cos θ − 2 = 0, so cos θ = 2/7 and sec θ = 7/2.

``check`` turns v until the two vectors are perpendicular."""
import math
from fractions import Fraction

PARAMS = {'m': 2, 'n': 4}
ANSWER = Fraction(7, 2)
VARIANTS = [{'n': 3}, {'m': 3}, {'n': 5}]


def solve(m=2, n=4):
    return Fraction(m * n - 1, n - m)


def check(m=2, n=4):
    def dot(t):
        v = (math.cos(t), math.sin(t))
        return (1 - m * v[0]) * (n + v[0]) + (-m * v[1]) * v[1]
    lo, hi = 0.0, math.pi / 2                    # dot < 0 at 0 and > 0 at 90°
    assert dot(lo) < 0 < dot(hi)
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if dot(mid) < 0 else (lo, mid)
    return 1 / math.cos(lo)
