"""ข้อ 8 — L{sin 10t} = 10/(s² + 100).

The answer is F at s = (1.0, 2.0, 3.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"w": 10.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"w": 1.0}, {"w": 3.0}, {"w": 0.5}]
TOL = 1e-8


def solve(w=10.0):
    return tuple(w / (s * s + w * w) for s in SS)


def check(w=10.0):
    return tuple(transform(lambda t: math.sin(w * t), s, tuple(0.5 * i for i in range(1, 40))) for s in SS)


ANSWER = solve()
