"""ข้อ 7.2 (digest 23) — xe^{y/x}dx + ye^{y/x}dy = 0: the common factor e^{y/x} cancels, x dx + y dy = 0, so x² + y² = C; y(1) = 0 gives
x² + y² = 1.

The IVP starts where dy/dx = −x/y is infinite, so the answer records the solution's x where y = 0.5 and y = 0.8. ``check`` integrates
dx/dy = −y/x by RK4 from (1, 0).
"""

import math

from otk.sheets._shared.calculus import trajectory

PARAMS = {"x0": 1.0}
YS = (0.5, 0.8)
VARIANTS = [{"x0": 2.0}, {"x0": 1.5}, {"x0": 3.0}]
TOL = 1e-8
NOTE = "Recorded as points of the particular solution x² + y² = 1 (where y = 0.5 and y = 0.8)."


def solve(x0=1.0):
    return tuple(math.sqrt(x0 * x0 - y * y) for y in YS)


def check(x0=1.0):
    return tuple(trajectory(lambda y, s: [-y / s[0]], 0.0, [x0], YS, 2000))


ANSWER = solve()
