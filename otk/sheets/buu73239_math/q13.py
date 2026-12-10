"""ข้อ 13 — L{e^{2t}sin 3t} = 3/((s − 2)² + 9).

The answer is F at s = (3.0, 4.0, 6.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 2.0, "w": 3.0}
SS = (3.0, 4.0, 6.0)
VARIANTS = [{"a": 0.0}, {"w": 1.0}, {"a": -1.0, "w": 2.0}]
TOL = 1e-8


def solve(a=2.0, w=3.0):
    return tuple(w / ((s - a) ** 2 + w * w) for s in SS)


def check(a=2.0, w=3.0):
    return tuple(transform(lambda t: math.exp(a * t) * math.sin(w * t), s, (1.0, 4.0)) for s in SS)


ANSWER = solve()
