"""ข้อ 16 — x = t^p, y = ln t (p = 2): dy/dx = (1/t)/(p t^{p−1}) = 1/(p t^p), d²y/dx² = (−1/t^{p+1})/(p t^{p−1}) = −1/(p t^{2p}) = −1/(2t⁴).

The answer is d²y/dx² at t = 1, 1.5. ``check`` writes y = ln(x)/p and differentiates twice numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"p": 2.0}
TS = (1.0, 1.5)
VARIANTS = [{"p": 1.0}, {"p": 3.0}, {"p": 0.5}]
TOL = 1e-6


def solve(p=2.0):
    return tuple(-1 / (p * t ** (2 * p)) for t in TS)


def check(p=2.0):
    return tuple(deriv2(lambda x: math.log(x) / p, t ** p, 1e-3) for t in TS)


ANSWER = solve()
