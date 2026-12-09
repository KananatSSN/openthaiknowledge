"""ข้อ 18 — dy/dx = (x²y − y)/(2xy² + x) = y(x² − 1)/(x(2y² + 1)): separating, (2y + 1/y)dy = (x − 1/x)dx, so
y² + ln|y| = x²/2 − ln|x| + C.

The answer is the solution through (1, y₀) (y₀ = 1, so C = 1/2) at x = 1.5, 2. ``solve`` solves the implicit equation by
bisection; ``check`` integrates the ODE by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 1.0}
XS = (1.5, 2.0)
VARIANTS = [{"y0": 2.0}, {"y0": 0.5}, {"y0": 3.0}]
TOL = 1e-8


def solve(y0=1.0):
    C = y0 * y0 + math.log(y0) - 0.5
    out = []
    for x in XS:
        rhs = x * x / 2 - math.log(x) + C
        lo, hi = 1e-12, 100.0
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if mid * mid + math.log(mid) < rhs else (lo, mid)
        out.append((lo + hi) / 2)
    return tuple(out)


def check(y0=1.0):
    return tuple(trajectory(lambda x, s: [s[0] * (x * x - 1) / (x * (2 * s[0] ** 2 + 1))], 1.0, [y0], XS, 2000))


ANSWER = solve()
