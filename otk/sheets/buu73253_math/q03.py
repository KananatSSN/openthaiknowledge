"""ข้อ 3 — L{f} by definition, f = e^{−rt} on [0, c), k for t ≥ c (r = 2, c = 5, k = −2):
F(s) = (1 − e^{−c(s+r)})/(s + r) + k e^{−cs}/s.

The answer is F at s = 1, 2, 3. ``check`` integrates numerically, cut at t = c (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"r": 2.0, "c": 5.0, "k": -2.0}
S = (1.0, 2.0, 3.0)
ANSWER = tuple((1 - math.exp(-5 * (s + 2))) / (s + 2) - 2 * math.exp(-5 * s) / s for s in S)
VARIANTS = [{"r": 1.0}, {"c": 0.5}, {"k": 3.0, "r": -0.5}]
TOL = 1e-8


def solve(r=2.0, c=5.0, k=-2.0):
    return tuple((1 - math.exp(-c * (s + r))) / (s + r) + k * math.exp(-c * s) / s for s in S)


def check(r=2.0, c=5.0, k=-2.0):
    return tuple(transform(lambda t: math.exp(-r * t) if t < c else k, s, (c,)) for s in S)
