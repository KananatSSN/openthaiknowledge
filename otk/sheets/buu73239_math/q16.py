"""ข้อ 16 — L⁻¹{1/(s + 2)} = e^{−2t}.

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"a": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"a": 0.0}, {"a": -1.0}, {"a": 5.0}]
TOL = 1e-7


def solve(a=2.0):
    return tuple(math.exp(-a * t) for t in TS)


def check(a=2.0):
    return tuple(talbot(lambda s: 1 / (s + a), t) for t in TS)


ANSWER = solve()
