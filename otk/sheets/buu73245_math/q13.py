"""ข้อ 13 — L⁻¹{4/s − 1/(s + 3) + 1/(s² + 4)} = 4 − e^{−3t} + (1/2)sin 2t.

The answer is f at t = (0.5, 1.0, 2.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"w": 2.0}
TS = (0.5, 1.0, 2.0)
VARIANTS = [{"w": 1.0}, {"w": 3.0}, {"w": 0.5}]
TOL = 1e-7


def solve(w=2.0):
    return tuple(4 - math.exp(-3 * t) + math.sin(w * t) / w for t in TS)


def check(w=2.0):
    return tuple(talbot(lambda s: 4 / s - 1 / (s + 3) + 1 / (s * s + w * w), t) for t in TS)


ANSWER = solve()
