"""ข้อ 18 (digest 24) — f = 2xyz² − xeʸ + z ln x + xz cos y: f_z = 4xyz + ln x + x cos y, f_zy = 4xz − x sin y.

The answer is the value at (x, y, z) = (1, 0.5, 2), (2, −1, 0.5). ``check`` differences f_z (itself differenced) in y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 2.0}
PTS = ((1.0, 0.5, 2.0), (2.0, -1.0, 0.5))
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": -3.0}]
TOL = 1e-6


def solve(a=2.0):
    return tuple(2 * a * x * z - x * math.sin(y) for x, y, z in PTS)


def check(a=2.0):
    def f(x, y, z):
        return a * x * y * z * z - x * math.exp(y) + z * math.log(x) + x * z * math.cos(y)

    return tuple(deriv(lambda t: deriv(lambda s: f(x, t, s), z, 1e-3), y, 1e-3) for x, y, z in PTS)


ANSWER = solve()
