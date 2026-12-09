"""ข้อ 8 — L{a − b u_c(t)cos(t − c) + k t⁴} (a = 3, b = 5, c = 6, k = 3): a/s − b s e^{−cs}/(s² + 1) + 24k/s⁵.

The answer is F at s = 1.5, 2, 3. ``check`` integrates numerically, cut at t = c (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 3.0, "b": 5.0, "c": 6.0, "k": 3.0}
S = (1.5, 2.0, 3.0)
ANSWER = tuple(3 / s - 5 * s * math.exp(-6 * s) / (s * s + 1) + 72 / s ** 5 for s in S)
VARIANTS = [{"c": 1.0}, {"b": -2.0}, {"k": 0.5, "a": 0.0}]
TOL = 1e-8


def solve(a=3.0, b=5.0, c=6.0, k=3.0):
    return tuple(a / s - b * s * math.exp(-c * s) / (s * s + 1) + 24 * k / s ** 5 for s in S)


def check(a=3.0, b=5.0, c=6.0, k=3.0):
    def f(t):
        return a - (b * math.cos(t - c) if t >= c else 0.0) + k * t ** 4

    return tuple(transform(f, s, (c,)) for s in S)
