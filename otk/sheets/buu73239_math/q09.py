"""ข้อ 9 — L{e^{−5t}} = 1/(s + 5).

The answer is F at s = (1.0, 2.0, 3.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": -5.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"a": 0.0}, {"a": -1.0}, {"a": 0.5}]
TOL = 1e-8


def solve(a=-5.0):
    return tuple(1 / (s - a) for s in SS)


def check(a=-5.0):
    return tuple(transform(lambda t: math.exp(a * t), s, ()) for s in SS)


ANSWER = solve()
