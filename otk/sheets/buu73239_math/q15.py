"""ข้อ 15 — L{(t − 1)⁵u₁(t) + t²u₃(t)} = 120e^{−s}/s⁶ + e^{−3s}(2/s³ + 6/s² + 9/s) (t² = (t − c)² + 2c(t − c) + c², c = 3).

The answer is F at s = (1.0, 2.0, 3.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"c": 3.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"c": 1.0}, {"c": 2.0}, {"c": 5.0}]
TOL = 1e-8


def solve(c=3.0):
    return tuple(120 * math.exp(-s) / s ** 6 + math.exp(-c * s) * (2 / s ** 3 + 2 * c / s ** 2 + c * c / s) for s in SS)


def check(c=3.0):
    return tuple(transform(lambda t: ((t - 1) ** 5 if t >= 1 else 0.0) + (t * t if t >= c else 0.0), s, (1.0, c)) for s in SS)


ANSWER = solve()
