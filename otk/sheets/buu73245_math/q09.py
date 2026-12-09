"""ข้อ 9 — L{(1/5)e^{3t}} = 1/(5(s − 3)).

The answer is F at s = (4.0, 5.0, 6.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 3.0}
SS = (4.0, 5.0, 6.0)
VARIANTS = [{"a": 0.0}, {"a": -2.0}, {"a": 1.0}]
TOL = 1e-8


def solve(a=3.0):
    return tuple(1 / (5 * (s - a)) for s in SS)


def check(a=3.0):
    return tuple(transform(lambda t: math.exp(a * t) / 5, s, ()) for s in SS)


ANSWER = solve()
