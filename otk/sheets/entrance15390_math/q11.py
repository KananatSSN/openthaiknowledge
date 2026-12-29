"""ข้อ 11 — the tangent has slope 5/2, so L is 2x + 5y = 17, and the centre is (1, −1).

``check`` takes the slope from a quotient and the least distance along L."""
from math import hypot, sqrt

PARAMS = {'d': -6}                              # 3x² + 2y² + dx + 4y − 1 = 0
ANSWER = 20 / 29 ** 0.5
TOL = 1e-6
VARIANTS = [{'d': -12}, {'d': 6}]


def solve(d=-6):
    return abs(2 * -d / 6 - 5 - 17) / sqrt(29)


def check(d=-6):
    def f(x):
        return x * x + sqrt(x) + 1
    m = -2e-5 / (f(1 + 1e-5) - f(1 - 1e-5))
    c = -d / 6

    def far(t):
        return hypot(1 + t - c, 3 + m * t + 1)
    lo, hi = -50.0, 50.0
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if far(a) < far(b) else (a, hi)
    return far(lo)
