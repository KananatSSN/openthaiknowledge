"""ข้อ 7 — L{cosh 10t + (1/5)e^{−3t}} = s/(s² − 100) + 1/(5(s + 3)).

The answer is F at s = (11.0, 12.0, 15.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"k": 10.0}
SS = (11.0, 12.0, 15.0)
VARIANTS = [{"k": 1.0}, {"k": 5.0}, {"k": 0.0}]
TOL = 1e-8


def solve(k=10.0):
    return tuple(s / (s * s - k * k) + 1 / (5 * (s + 3)) for s in SS)


def check(k=10.0):
    return tuple(transform(lambda t: math.cosh(k * t) + math.exp(-3 * t) / 5, s, ()) for s in SS)


ANSWER = solve()
