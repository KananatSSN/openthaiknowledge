"""ข้อ 10 — L{sinh 2t} = 2/(s² − 4).

The answer is F at s = (3.0, 4.0, 6.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"k": 2.0}
SS = (3.0, 4.0, 6.0)
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": 2.5}]
TOL = 1e-8


def solve(k=2.0):
    return tuple(k / (s * s - k * k) for s in SS)


def check(k=2.0):
    return tuple(transform(lambda t: math.sinh(k * t), s, ()) for s in SS)


ANSWER = solve()
