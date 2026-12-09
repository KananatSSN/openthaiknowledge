"""ข้อ 7.1 (digest 22) — (x + xy²)dx − (xy cos x)dy = 0: dividing by x(1 + y²)cos x, sec x dx = y dy/(1 + y²), so
ln|sec x + tan x| − (1/2)ln(1 + y²) = C.

The answer is the solution through (0, y₀) (y₀ = 1, C = −(1/2)ln 2) at x = 0.5, 1: 1 + y² = 2(sec x + tan x)². ``check`` integrates
dy/dx = (1 + y²)/(y cos x) by RK4.
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"y0": 1.0}
XS = (0.5, 1.0)
VARIANTS = [{"y0": 2.0}, {"y0": 0.5}, {"y0": 3.0}]
TOL = 1e-8


def solve(y0=1.0):
    return tuple(math.sqrt((1 + y0 * y0) * (1 / math.cos(x) + math.tan(x)) ** 2 - 1) for x in XS)


def check(y0=1.0):
    return tuple(trajectory(lambda x, s: [(1 + s[0] ** 2) / (s[0] * math.cos(x))], 0.0, [y0], XS, 2000))


ANSWER = solve()
