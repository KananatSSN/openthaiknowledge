"""ข้อ 10 — L{4t³ − 8e^{5t}cosh 2t} = 24/s⁴ − 8(s − 5)/((s − 5)² − 4).

The answer is F at s = (8.0, 9.0, 11.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 5.0}
SS = (8.0, 9.0, 11.0)
VARIANTS = [{"a": 0.0}, {"a": 1.0}, {"a": -3.0}]
TOL = 1e-8


def solve(a=5.0):
    return tuple(24 / s ** 4 - 8 * (s - a) / ((s - a) ** 2 - 4) for s in SS)


def check(a=5.0):
    return tuple(transform(lambda t: 4 * t ** 3 - 8 * math.exp(a * t) * math.cosh(2 * t), s, (1.0, 4.0)) for s in SS)


ANSWER = solve()
