"""ข้อ 11 — L{15u₁(t) + (t − 2)u₁₀(t)} = 15e^{−s}/s + e^{−cs}(1/s² + (c − 2)/s) = 15e^{−s}/s + e^{−10s}(1/s² + 8/s) (c = 10).

The answer is F at s = (0.5, 1.0, 2.0). ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"c": 10.0}
SS = (0.5, 1.0, 2.0)
VARIANTS = [{"c": 3.0}, {"c": 5.0}, {"c": 1.5}]
TOL = 1e-8


def solve(c=10.0):
    return tuple(15 * math.exp(-s) / s + math.exp(-c * s) * (1 / s ** 2 + (c - 2) / s) for s in SS)


def check(c=10.0):
    return tuple(transform(lambda t: (15.0 if t >= 1 else 0.0) + (t - 2 if t >= c else 0.0), s, (1.0, c, 60.0, 90.0)) for s in SS)


ANSWER = solve()
