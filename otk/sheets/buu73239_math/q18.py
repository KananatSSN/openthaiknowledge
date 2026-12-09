"""ข้อ 18 — L⁻¹{s/(s² + 4)} = cos 2t.

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"w": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"w": 1.0}, {"w": 3.0}, {"w": 0.5}]
TOL = 1e-7


def solve(w=2.0):
    return tuple(math.cos(w * t) for t in TS)


def check(w=2.0):
    return tuple(talbot(lambda s: s / (s * s + w * w), t) for t in TS)


ANSWER = solve()
