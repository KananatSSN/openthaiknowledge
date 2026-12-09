"""ข้อ 26 — y = t^t, x = k t (k = 3): dy/dx = (t^t(1 + ln t))/k.

The answer is dy/dx at t = 0.5, 1, 2. ``check`` writes y as a function of x (t = x/k) and differences.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"k": 1.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=3.0):
    return tuple(t ** t * (1 + math.log(t)) / k for t in TS)


def check(k=3.0):
    return tuple(deriv(lambda x: (x / k) ** (x / k), k * t) for t in TS)


ANSWER = solve()
