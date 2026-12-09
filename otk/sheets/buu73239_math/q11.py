"""ข้อ 11 — L{t cos 7t} = (s² − 49)/(s² + 49)².

The answer is F at s = (1.0, 2.0, 3.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"w": 7.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"w": 1.0}, {"w": 2.0}, {"w": 0.5}]
TOL = 1e-8


def solve(w=7.0):
    return tuple((s * s - w * w) / (s * s + w * w) ** 2 for s in SS)


def check(w=7.0):
    return tuple(transform(lambda t: t * math.cos(w * t), s, (1.0, 4.0)) for s in SS)


ANSWER = solve()
