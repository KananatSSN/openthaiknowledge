"""ข้อ 22 — x = 2t² − c, y = √t (c = 5): dy/dx = (1/(2√t))/(4t) = 1/(8t^{3/2}), d²y/dx² = (−3/(16t^{5/2}))/(4t) = −3/(64t^{7/2}).

The answer is d²y/dx² at t = 1, 2. ``check`` writes y as a function of x (t = √((x + c)/2)) and differentiates twice
numerically (buu73217 ``_num.deriv2``).
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"c": 5.0}
TS = (1.0, 2.0)
ANSWER = tuple(-3 / (64 * t ** 3.5) for t in TS)
VARIANTS = [{"c": 0.0}, {"c": -1.0}, {"c": 2.0}]
TOL = 1e-6


def solve(c=5.0):
    return tuple(-3 / (64 * t ** 3.5) for t in TS)


def check(c=5.0):
    return tuple(deriv2(lambda x: math.sqrt(math.sqrt((x + c) / 2)), 2 * t * t - c, 1e-3) for t in TS)
