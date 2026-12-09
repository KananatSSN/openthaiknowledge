"""ข้อ 19 — 2y² + 3xy + 2x = c (c = 7): implicitly 4yy′ + 3y + 3xy′ + 2 = 0, y′ = −(3y + 2)/(3x + 4y).

Evaluated on the curve at x = 1 (the branch y > 0: 2y² + 3y − 5 = 0, y = 1), so y′ = −5/7. ``check`` finds the curve's y at
x = 1 ± h by bisection on [0, 5] and differences.
"""

PARAMS = {"c": 7.0}
VARIANTS = [{"c": 10.0}, {"c": 5.0}, {"c": 20.0}]
TOL = 1e-6


def _curve_y(c, x):
    def g(y):
        return 2 * y * y + 3 * x * y + 2 * x - c

    lo, hi = 0.0, 5.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def solve(c=7.0):
    x, y = 1.0, _curve_y(c, 1.0)
    return -(3 * y + 2) / (3 * x + 4 * y)


def check(c=7.0):
    h = 1e-4
    d1 = (_curve_y(c, 1 + h) - _curve_y(c, 1 - h)) / (2 * h)
    d2 = (_curve_y(c, 1 + h / 2) - _curve_y(c, 1 - h / 2)) / h
    return (4 * d2 - d1) / 3


ANSWER = -5 / 7
