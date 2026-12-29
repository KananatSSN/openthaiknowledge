"""ข้อ 20 — The radius to A has slope √3, so the tangent has slope −1/√3 and B is √3(1 + √3) = 3 + √3 to the right of A.

``check`` finds B from the length of the tangent, √(x² + 4x + 1)."""
from math import sqrt

PARAMS = {'up': 1}                              # the tangent at (−1, 1 + √3), or at (−1, 1 − √3)
ANSWER = sqrt(3) + 3
VARIANTS = [{'up': -1}]


def solve(up=1):
    return abs((1 + up * sqrt(3)) * up * sqrt(3))


def check(up=1):
    y = 1 + up * sqrt(3)

    def gap(x):                                 # the distance to A squared less the power of the point
        return (x + 1) ** 2 + y * y - (x * x + 4 * x + 1)
    lo, hi = -100.0, 100.0
    for _ in range(100):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if gap(lo) * gap(m) > 0 else (lo, m)
    return abs(lo + 1)
