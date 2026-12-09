"""ข้อ 18 — x = e^{2t}, y = k t² (k = 3): dy/dx = 2kt/(2e^{2t}) = kt e^{−2t}, d²y/dx² = k(1 − 2t)e^{−2t}/(2e^{2t}) = 3(1 − 2t)e^{−4t}/2.

The answer is d²y/dx² at t = 0.25, 1. ``check`` writes y as a function of x (t = ln x/2) and differentiates twice numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"k": 3.0}
TS = (0.25, 1.0)
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=3.0):
    return tuple(k * (1 - 2 * t) * math.exp(-4 * t) / 2 for t in TS)


def check(k=3.0):
    return tuple(deriv2(lambda x: k * (math.log(x) / 2) ** 2, math.exp(2 * t), 1e-3) for t in TS)


ANSWER = solve()
