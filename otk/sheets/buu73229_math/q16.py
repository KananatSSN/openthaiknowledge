"""ข้อ 16 — x²y − ln y = k arcsin x (k = 2): 2xy + x²y′ − y′/y = k/√(1 − x²), so y′ = y(k/√(1 − x²) − 2xy)/(x²y − 1).

Evaluated on the branch with y < 1/x² at x = 0.5 (y by bisection, where x²y − ln y decreases). ``check`` finds that branch's
y at 0.5 ± h and differences.
"""

import math

PARAMS = {"k": 2.0}
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k, x):
    lo, hi = 1e-9, 1 / (x * x)
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if x * x * mid - math.log(mid) > k * math.asin(x) else (lo, mid)
    return (lo + hi) / 2


def solve(k=2.0):
    x = 0.5
    y = _y(k, x)
    return y * (k / math.sqrt(1 - x * x) - 2 * x * y) / (x * x * y - 1)


def check(k=2.0):
    h = 1e-4
    d1 = (_y(k, 0.5 + h) - _y(k, 0.5 - h)) / (2 * h)
    d2 = (_y(k, 0.5 + h / 2) - _y(k, 0.5 - h / 2)) / h
    return (4 * d2 - d1) / 3


ANSWER = solve()
