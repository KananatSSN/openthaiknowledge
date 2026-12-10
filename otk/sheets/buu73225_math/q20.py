"""ข้อ 20 — ลูกโป่งทรงกลม dV/dt = q (q = 16 in³/min), r = 2: V = (4/3)πr³, dV/dt = 4πr²dr/dt, dr/dt = q/(4πr²) = 1/π.

The answer is 1/π. ``check`` differences V(r) numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"q": 16.0, "r": 2.0}
ANSWER = 1 / math.pi
VARIANTS = [{"q": 4.0}, {"r": 5.0}, {"q": 100.0, "r": 1.0}]
TOL = 1e-9


def solve(q=16.0, r=2.0):
    return q / (4 * math.pi * r * r)


def check(q=16.0, r=2.0):
    return q / deriv(lambda s: 4 / 3 * math.pi * s ** 3, r)
