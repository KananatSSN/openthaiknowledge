"""ข้อ 5 — y″ + 3y′ = be^{2x} (b = 3), y_c = c₁ + c₂e^{−3x}: y_p = Ae^{2x} with (4 + 6)A = b, A = 3/10.

The answer is A. ``check`` integrates the IVP y(0) = y′(0) = 0 by RK4 and projects on (1, e^{−3x}, e^{2x}).
"""

import math

from otk.sheets._shared.calculus import project, trajectory

PARAMS = {"b": 3.0}
ANSWER = 0.3
VARIANTS = [{"b": 10.0}, {"b": -1.0}, {"b": 5.0}]
TOL = 1e-7


def solve(b=3.0):
    return b / 10


def check(b=3.0):
    xs = [i / 8 for i in range(9)]
    ys = trajectory(lambda x, s: [s[1], b * math.exp(2 * x) - 3 * s[1]], 0.0, [0.0, 0.0], xs, 1000)
    return project(xs, ys, [lambda x: 1.0, lambda x: math.exp(-3 * x), lambda x: math.exp(2 * x)])[2]
