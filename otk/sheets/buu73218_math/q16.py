"""ข้อ 16 — y³ − 2x + 2x²y = c (c = 4): implicitly 3y²y′ − 2 + 4xy + 2x²y′ = 0, y′ = (2 − 4xy)/(3y² + 2x²).

Evaluated where the curve crosses x = 1 (y by bisection on [0, 3]). The answer is that slope. ``check`` finds the
curve's y at x = 1 ± h and differences.
"""

PARAMS = {"c": 4.0}
VARIANTS = [{"c": 2.0}, {"c": 8.0}, {"c": 1.0}]
TOL = 1e-6


def _curve_y(c, x):
    def g(y):
        return y ** 3 - 2 * x + 2 * x * x * y - c

    lo, hi = -1.0, 3.0
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if g(lo) * g(mid) > 0 else (lo, mid)
    return (lo + hi) / 2


def solve(c=4.0):
    x, y = 1.0, _curve_y(c, 1.0)
    return (2 - 4 * x * y) / (3 * y * y + 2 * x * x)


def check(c=4.0):
    h = 1e-4
    d1 = (_curve_y(c, 1 + h) - _curve_y(c, 1 - h)) / (2 * h)
    d2 = (_curve_y(c, 1 + h / 2) - _curve_y(c, 1 - h / 2)) / h
    return (4 * d2 - d1) / 3


ANSWER = solve()
