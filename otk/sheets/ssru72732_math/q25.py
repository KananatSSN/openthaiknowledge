"""ข้อ 7.4 (digest 25) — sin x·y′ + y cos x = 1/(x² + 1): (y sin x)′ = 1/(x² + 1), so y sin x = arctan x + C.

The answer is the solution through (π/2, y₀) (y₀ = 1, C = 1 − arctan(π/2)) at x = 1, 2. ``check`` integrates
y′ = (1/(x² + 1) − y cos x)/sin x by RK4 from π/2.
"""

import math

from otk.sheets._shared.calculus import rk4

PARAMS = {"y0": 1.0}
XS = (1.0, 2.0)
VARIANTS = [{"y0": 0.0}, {"y0": -2.0}, {"y0": 3.0}]
TOL = 1e-8


def solve(y0=1.0):
    C = y0 - math.atan(math.pi / 2)
    return tuple((math.atan(x) + C) / math.sin(x) for x in XS)


def check(y0=1.0):
    def f(x, s):
        return [(1 / (x * x + 1) - s[0] * math.cos(x)) / math.sin(x)]

    return tuple(float(rk4(f, math.pi / 2, [y0], x, 4000)[0]) for x in XS)


ANSWER = solve()
