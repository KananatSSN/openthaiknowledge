"""ข้อ 14 — L⁻¹{e^{−3s}/(s² − 16)} = (1/4)sinh(4(t − 3))u₃(t).

The answer is f at t = (2.0, 4.0, 5.0). ``check`` inverts F by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import invert

PARAMS = {"c": 3.0}
TS = (2.0, 4.0, 5.0)
VARIANTS = [{"c": 1.0}, {"c": 0.5}, {"c": 4.5}]
TOL = 1e-7


def solve(c=3.0):
    return tuple(math.sinh(4 * (t - c)) / 4 if t > c else 0.0 for t in TS)


def check(c=3.0):
    return invert([(lambda s: 1 / (s * s - 16), c)], TS, sigma=5.0)[0]


ANSWER = solve()
