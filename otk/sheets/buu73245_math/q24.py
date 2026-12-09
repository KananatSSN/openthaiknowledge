"""ข้อ 14 (digest 24) — u = sin(x − ct) in u_tt − k²u_xx = 0 (k = c): u_tt = −c²sin(x − ct), u_xx = −sin(x − ct), so the residual is
(k² − c²)sin(x − ct) = 0: yes, it is a solution.

The answer records the residual at (x, t) = (0.3, 0.5), (−1, 2) (c = 2): zero. ``check`` differences u numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv2

PARAMS = {"c": 2.0, "k": 2.0}
PTS = ((0.3, 0.5), (-1.0, 2.0))
ANSWER = (0.0, 0.0)
VARIANTS = [{"c": 1.0, "k": 1.0}, {"k": 3.0}, {"c": 0.5}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the residual of the equation at two points."


def solve(c=2.0, k=2.0):
    return tuple((k * k - c * c) * math.sin(x - c * t) for x, t in PTS)


def check(c=2.0, k=2.0):
    def u(x, t):
        return math.sin(x - c * t)

    return tuple(deriv2(lambda s: u(x, s), t, 1e-3) - k * k * deriv2(lambda s: u(s, t), x, 1e-3) for x, t in PTS)
