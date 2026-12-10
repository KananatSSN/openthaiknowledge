"""ข้อ 11 — (1/cos x)y′ = 1/(6y² + 2y), y(0) = y₀ (y₀ = −1): (6y² + 2y)dy = cos x dx, 2y³ + y² = sin x + C with C = 2y₀³ + y₀² = −1:
2y³ + y² = sin x − 1.

The answer is y at x = 0.5 and 1, solving the cubic on the branch through y₀ by bisection (2y³ + y² increases for y < −1/3).
``check`` integrates the ODE by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": -1.0}
XS = (0.5, 1.0)
VARIANTS = [{"y0": -2.0}, {"y0": -1.2}, {"y0": -1.5}]
TOL = 1e-8


def solve(y0=-1.0):
    C = 2 * y0 ** 3 + y0 * y0
    out = []
    for x in XS:
        rhs = math.sin(x) + C
        lo, hi = -50.0, -1 / 3
        for _ in range(200):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if 2 * mid ** 3 + mid * mid < rhs else (lo, mid)
        out.append((lo + hi) / 2)
    return tuple(out)


def check(y0=-1.0):
    return tuple(trajectory(lambda x, s: [math.cos(x) / (6 * s[0] ** 2 + 2 * s[0])], 0.0, [y0], XS, 2000))


ANSWER = solve()
