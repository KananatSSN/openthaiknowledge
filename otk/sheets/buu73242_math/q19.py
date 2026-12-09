"""ข้อ 14 (digest 19) — u = e^{ax + bt} with (a, b) = (2, −1) in u_tt + u_xx = 5u: u_tt + u_xx = (b² + a²)u = 5u, so it is a solution.

A "show that" item; the answer records the residual u_tt + u_xx − 5u at (x, t) = (0.3, 0.5), (−1, 2): zero. ``check`` differences u
numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"a": 2.0, "b": -1.0}
PTS = ((0.3, 0.5), (-1.0, 2.0))
ANSWER = (0.0, 0.0)
VARIANTS = [{"a": 1.0, "b": 2.0}, {"a": 1.0}, {"b": 0.5}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the residual of the equation at two points."


def solve(a=2.0, b=-1.0):
    return tuple((a * a + b * b - 5) * math.exp(a * x + b * t) for x, t in PTS)


def check(a=2.0, b=-1.0):
    def u(x, t):
        return math.exp(a * x + b * t)

    return tuple(deriv2(lambda s: u(x, s), t, 1e-3) + deriv2(lambda s: u(s, t), x, 1e-3) - 5 * u(x, t) for x, t in PTS)
