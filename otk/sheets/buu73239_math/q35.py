"""ข้อ 35 — u = e^{kx + sin t} (k = 3) solves u_t − (1/k²)(cos t)u_xx = 0: u_t = (cos t)u and u_xx = k²u, so the residual is
(cos t)u − (1/k²)(cos t)k²u = 0.

A "show that" item; the answer records the residual at (x, t) = (0.3, 0.7), (−0.5, 2). ``check`` differences u numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv, deriv2

PARAMS = {"k": 3.0}
PTS = ((0.3, 0.7), (-0.5, 2.0))
ANSWER = (0.0, 0.0)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-6
NOTE = "A 'show that' item; recorded as the residual of the equation at two points."


def solve(k=3.0):
    out = []
    for x, t in PTS:
        u = math.exp(k * x + math.sin(t))
        out.append(math.cos(t) * u - math.cos(t) * k * k * u / (k * k))
    return tuple(out)


def check(k=3.0):
    def u(x, t):
        return math.exp(k * x + math.sin(t))

    return tuple(deriv(lambda s: u(x, s), t) - math.cos(t) / (k * k) * deriv2(lambda s: u(s, t), x, 1e-3) for x, t in PTS)
