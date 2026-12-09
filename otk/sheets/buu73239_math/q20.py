"""ข้อ 20 — L⁻¹{1/(s² − 9)} = sinh(3t)/3.

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"k": 3.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=3.0):
    return tuple(math.sinh(k * t) / k for t in TS)


def check(k=3.0):
    return tuple(talbot(lambda s: 1 / (s * s - k * k), t) for t in TS)


ANSWER = solve()
