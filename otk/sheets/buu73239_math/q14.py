"""ข้อ 14 — L{2 sin t − 5e^{2t}} = 2/(s² + 1) − 5/(s − 2).

The answer is F at s = (3.0, 4.0, 6.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"A": 2.0, "B": -5.0}
SS = (3.0, 4.0, 6.0)
VARIANTS = [{"A": 0.0}, {"B": 1.0}, {"A": -3.0, "B": 2.0}]
TOL = 1e-8


def solve(A=2.0, B=-5.0):
    return tuple(A / (s * s + 1) + B / (s - 2) for s in SS)


def check(A=2.0, B=-5.0):
    return tuple(transform(lambda t: A * math.sin(t) + B * math.exp(2 * t), s, ()) for s in SS)


ANSWER = solve()
