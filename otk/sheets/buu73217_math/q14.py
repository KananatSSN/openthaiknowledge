"""ข้อ 14 — cos(x − y) = 3x²y + xy³ − c (c = 5): implicitly, dy/dx = −(6xy + y³ + sin(x − y))/(3x² + 3xy² − sin(x − y)).

Evaluated where the curve crosses x = 1 (y found by bisection on [0, 3]). The answer is that slope. ``check`` finds the
curve's y at x = 1 ± h by bisection too and differences.
"""

import math

PARAMS = {"c": 5.0}
VARIANTS = [{"c": 4.0}, {"c": 6.0}, {"c": 8.0}]
TOL = 1e-6


def _curve_y(c, x):
    def g(y):
        return math.cos(x - y) - 3 * x * x * y - x * y ** 3 + c

    lo, hi = 0.0, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def solve(c=5.0):
    x = 1.0
    y = _curve_y(c, x)
    return -(6 * x * y + y ** 3 + math.sin(x - y)) / (3 * x * x + 3 * x * y * y - math.sin(x - y))


def check(c=5.0):
    h = 1e-4
    d1 = (_curve_y(c, 1 + h) - _curve_y(c, 1 - h)) / (2 * h)
    d2 = (_curve_y(c, 1 + h / 2) - _curve_y(c, 1 - h / 2)) / h
    return (4 * d2 - d1) / 3


ANSWER = solve()
