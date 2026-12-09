"""ข้อ 37 — u_t + cu_x = sin x, u(x, 0) = 0 (c = 2): along x = x₀ + ct, du/dt = sin(x₀ + ct), so u = (cos(x − ct) − cos x)/c.

The answer is u at (x, t) = (1, 1), (0.5, 2), (−1, 0.3). ``check`` integrates along the characteristic by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 2.0}
PTS = ((1.0, 1.0), (0.5, 2.0), (-1.0, 0.3))
VARIANTS = [{"c": 1.0}, {"c": -1.0}, {"c": 0.5}]
TOL = 1e-9


def solve(c=2.0):
    return tuple((math.cos(x - c * t) - math.cos(x)) / c for x, t in PTS)


def check(c=2.0):
    return tuple(gauss(lambda s: math.sin(x - c * t + c * s), 0.0, t) for x, t in PTS)


ANSWER = solve()
