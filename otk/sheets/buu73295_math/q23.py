"""ข้อ 18 (digest 23) — f = 2xyz² − xeʸ + z ln x + xz cos y (a = 2): f_x = 2yz² − eʸ + z/x + z cos y.

The answer is the value at (x, y, z) = (1, 0.5, 2), (2, −1, 0.5). ``check`` differences f in x numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 2.0}
PTS = ((1.0, 0.5, 2.0), (2.0, -1.0, 0.5))
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": -3.0}]
TOL = 1e-7


def solve(a=2.0):
    return tuple(a * y * z * z - math.exp(y) + z / x + z * math.cos(y) for x, y, z in PTS)


def check(a=2.0):
    def f(x, y, z):
        return a * x * y * z * z - x * math.exp(y) + z * math.log(x) + x * z * math.cos(y)

    return tuple(deriv(lambda s: f(s, y, z), x) for x, y, z in PTS)


ANSWER = solve()
