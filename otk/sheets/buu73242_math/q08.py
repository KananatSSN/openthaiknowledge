"""ข้อ 8 — L{t³e^{5t} − e^{5t}sin 2t} = 6/(s − 5)⁴ − 2/((s − 5)² + 4).

The answer is F at s = (6.0, 7.0, 9.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 5.0}
SS = (6.0, 7.0, 9.0)
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": -2.0}]
TOL = 1e-8


def solve(a=5.0):
    return tuple(6 / (s - a) ** 4 - 2 / ((s - a) ** 2 + 4) for s in SS)


def check(a=5.0):
    return tuple(transform(lambda t: t ** 3 * math.exp(a * t) - math.exp(a * t) * math.sin(2 * t), s, (1.0, 4.0)) for s in SS)


ANSWER = solve()
