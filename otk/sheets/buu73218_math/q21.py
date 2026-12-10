"""ข้อ 21 — ลูกโป่งลอยขึ้น v = 8 ft/s, ห่างผู้สังเกต L = 120 ft: D = √(L² + h²), dD/dt = (h/D)v; at h = 50, D = 130, so
dD/dt = 50·8/130 = 40/13 ft/s.

The answer is 40/13. ``check`` differences D(h(t)) in time numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"v": 8.0, "L": 120.0, "h": 50.0}
ANSWER = 40 / 13
VARIANTS = [{"v": 5.0}, {"L": 40.0}, {"h": 90.0, "L": 120.0}]
TOL = 1e-8


def solve(v=8.0, L=120.0, h=50.0):
    return h * v / math.sqrt(L * L + h * h)


def check(v=8.0, L=120.0, h=50.0):
    t0 = h / v
    return deriv(lambda t: math.sqrt(L * L + (v * t) ** 2), t0)
