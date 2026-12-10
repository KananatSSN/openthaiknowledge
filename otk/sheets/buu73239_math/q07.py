"""ข้อ 7 — f = 1 (t < c), t (t ≥ c), c = 2: f = 1 + ((t − c) + c − 1)u_c, F(s) = 1/s + e^{−cs}(1/s² + (c − 1)/s) = 1/s + e^{−2s}(1/s + 1/s²).

The answer is F at s = 1, 2, 3. ``check`` integrates f e^{−st} numerically (buu73255 ``_lap.transform``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"c": 2.0}
SS = (1.0, 2.0, 3.0)
VARIANTS = [{"c": 1.0}, {"c": 3.0}, {"c": 0.5}]
TOL = 1e-9


def solve(c=2.0):
    return tuple(1 / s + math.exp(-c * s) * (1 / s ** 2 + (c - 1) / s) for s in SS)


def check(c=2.0):
    return tuple(transform(lambda t: 1.0 if t < c else t, s, (c,)) for s in SS)


ANSWER = solve()
