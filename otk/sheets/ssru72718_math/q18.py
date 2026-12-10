"""ข้อ 18 — f(2g(x)/(1 + x)) = x arctan x, g(1) = 2, g′(1) = 0: at x = 1 the inner value is 2 and its derivative is
2(g′·2 − g)/4 = −1, while the right side's derivative is arctan 1 + 1/2; so f′(2)·(−1) = π/4 + 1/2 and f′(2) = −π/4 − 1/2.

The answer is f′(2). ``check`` takes a concrete g (g = 2 + d(x − 1) + 0.3(x − 1)², d = g′(1) = 0), builds f near 2 by inverting
the inner function (bisection) and differences f numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"d": 0.0}
ANSWER = -math.pi / 4 - 0.5
VARIANTS = [{"d": 2.0}, {"d": -0.5}, {"d": 0.3}]
TOL = 1e-6


def solve(d=0.0):
    inner = 2 * (d * 2 - 2) / 4                    # 2(g′(1)(1 + 1) − g(1))/(1 + 1)²
    return (math.pi / 4 + 0.5) / inner


def check(d=0.0):
    def g(x):
        return 2 + d * (x - 1) + 0.3 * (x - 1) ** 2

    def u(x):
        return 2 * g(x) / (1 + x)

    def f(v):
        lo, hi = 0.8, 1.2                            # u is monotone here (u′(1) ≠ 0)
        rising = u(hi) > u(lo)
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if (u(mid) < v) == rising else (lo, mid)
        x = (lo + hi) / 2
        return x * math.atan(x)

    return deriv(f, u(1.0), 1e-3)
