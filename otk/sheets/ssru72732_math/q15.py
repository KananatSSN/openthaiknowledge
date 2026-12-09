"""ข้อ 5.1 (digest 15) — f = ln(sec(xy)): f_x = y tan(xy), f_xy = tan(xy) + xy sec²(xy).

The answer is f_xy at (0.5, 0.8), (−0.3, 1.2). ``check`` differences f twice (nested Richardson differences).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
PTS = ((0.5, 0.8), (-0.3, 1.2))
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=1.0):
    """f = k ln(sec(xy))."""
    return tuple(k * (math.tan(x * y) + x * y / math.cos(x * y) ** 2) for x, y in PTS)


def check(k=1.0):
    def f(x, y):
        return k * math.log(1 / math.cos(x * y))

    return tuple(deriv(lambda t: deriv(lambda s: f(s, t), x, 1e-3), y, 1e-3) for x, y in PTS)


ANSWER = solve()
