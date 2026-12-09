"""ข้อ 5 — L{f} by definition, f = e^{−t} on [0, c), k for t ≥ c (c = 5, k = −1):
F(s) = (1 − e^{−c(s+1)})/(s + 1) + k e^{−cs}/s.

The answer is F at s = 1, 2, 3. ``check`` integrates numerically, cut at t = c (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"c": 5.0, "k": -1.0}
S = (1.0, 2.0, 3.0)
ANSWER = tuple((1 - math.exp(-5 * (s + 1))) / (s + 1) - math.exp(-5 * s) / s for s in S)
VARIANTS = [{"c": 1.0}, {"k": 2.0}, {"c": 0.5, "k": 3.0}]
TOL = 1e-8


def solve(c=5.0, k=-1.0):
    return tuple((1 - math.exp(-c * (s + 1))) / (s + 1) + k * math.exp(-c * s) / s for s in S)


def check(c=5.0, k=-1.0):
    return tuple(transform(lambda t: math.exp(-t) if t < c else k, s, (c,)) for s in S)
