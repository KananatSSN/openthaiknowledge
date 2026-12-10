"""ข้อ 15 — dy/dx = (1 − x)/(x²y − x²), y(1) = y₀ (y₀ = 2): (y − 1)dy = (x^{−2} − 1/x)dx, so y²/2 − y = −1/x − ln|x| + C with
C = y₀²/2 − y₀ + 1 = 1: y²/2 − y = −1/x − ln x + 1, the branch y = 1 + √(1 + 2(C − 1/x − ln x)) through (1, 2).

The answer is y at x = 1.5, 2, 2.5. ``check`` integrates the equation with RK4 from x = 1.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 2.0}
XS = (1.5, 2.0, 2.5)
VARIANTS = [{"y0": 2.5}, {"y0": 3.0}, {"y0": 4.0}]
TOL = 1e-7


def solve(y0=2.0):
    c = y0 * y0 / 2 - y0 + 1
    return tuple(1 + math.sqrt(1 + 2 * (c - 1 / x - math.log(x))) for x in XS)


def check(y0=2.0):
    return tuple(trajectory(lambda x, s: [(1 - x) / (x * x * (s[0] - 1))], 1.0, [y0], XS))


ANSWER = solve()
