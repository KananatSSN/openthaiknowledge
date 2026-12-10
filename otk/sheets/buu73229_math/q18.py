"""ข้อ 18 — x = t²/2 − 1, y = t³/3 − c t² (c = 1): dy/dx = (t² − 2ct)/t = t − 2c, d²y/dx² = 1/t.

The answer is d²y/dx² at t = 1, 2. ``check`` writes y as a function of x (t = √(2(x + 1)), t > 0) and differentiates twice
numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"c": 1.0}
TS = (1.0, 2.0)
VARIANTS = [{"c": 0.0}, {"c": 3.0}, {"c": -2.0}]
TOL = 1e-6


def solve(c=1.0):
    return tuple(1 / t for t in TS)


def check(c=1.0):
    def y(x):
        t = math.sqrt(2 * (x + 1))
        return t ** 3 / 3 - c * t * t

    return tuple(deriv2(y, t * t / 2 - 1, 1e-3) for t in TS)


ANSWER = solve()
