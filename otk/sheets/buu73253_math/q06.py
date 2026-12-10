"""ข้อ 6 — L{a t − b u_c(t)cos(t − c) + k e^{2t}cosh 3t} (a = 2, b = 5, c = 8, k = 3):
a/s² − b s e^{−cs}/(s² + 1) + k(s − 2)/((s − 2)² − 9).

The answer is F at s = 6, 7, 8. ``check`` integrates numerically, cut at t = c (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 2.0, "b": 5.0, "c": 8.0, "k": 3.0}
S = (6.0, 7.0, 8.0)
ANSWER = tuple(2 / s ** 2 - 5 * s * math.exp(-8 * s) / (s * s + 1) + 3 * (s - 2) / ((s - 2) ** 2 - 9) for s in S)
VARIANTS = [{"c": 0.5}, {"b": -2.0}, {"k": 1.0, "a": 0.0}]
TOL = 1e-8


def solve(a=2.0, b=5.0, c=8.0, k=3.0):
    return tuple(a / s ** 2 - b * s * math.exp(-c * s) / (s * s + 1) + k * (s - 2) / ((s - 2) ** 2 - 9) for s in S)


def check(a=2.0, b=5.0, c=8.0, k=3.0):
    def f(t):
        return a * t - (b * math.cos(t - c) if t >= c else 0.0) + k * math.exp(2 * t) * math.cosh(3 * t)

    return tuple(transform(f, s, (c,)) for s in S)
