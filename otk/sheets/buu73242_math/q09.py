"""ข้อ 9 — L{(1/3)u₅(t) + (t + 2)u₈(t)} = e^{−5s}/(3s) + e^{−8s}(1/s² + (c + 2)/s) = e^{−5s}/(3s) + e^{−8s}(1/s² + 10/s) (c = 8).

The answer is F at s = (1.0, 2.0, 3.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"c": 8.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"c": 6.0}, {"c": 10.0}, {"c": 5.5}]
TOL = 1e-8


def solve(c=8.0):
    return tuple(math.exp(-5 * s) / (3 * s) + math.exp(-c * s) * (1 / s ** 2 + (c + 2) / s) for s in SS)


def check(c=8.0):
    return tuple(transform(lambda t: (1 / 3 if t >= 5 else 0.0) + (t + 2 if t >= c else 0.0), s, (5.0, c)) for s in SS)


ANSWER = solve()
