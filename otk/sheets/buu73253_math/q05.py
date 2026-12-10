"""ข้อ 5 — L{a e^{−2t−π} − b e^{2t} sin 3t − k t⁵eᵗ} (a = 4, b = 7, k = 2) from the table:
a e^{−π}/(s + 2) − 3b/((s − 2)² + 9) − 120k/(s − 1)⁶.

The answer is F at s = 4, 5, 6. ``check`` integrates numerically (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 4.0, "b": 7.0, "k": 2.0}
S = (4.0, 5.0, 6.0)
ANSWER = tuple(4 * math.exp(-math.pi) / (s + 2) - 21 / ((s - 2) ** 2 + 9) - 240 / (s - 1) ** 6 for s in S)
VARIANTS = [{"a": -1.0}, {"b": 0.0}, {"k": 1.0, "a": 3.0}]
TOL = 1e-8


def solve(a=4.0, b=7.0, k=2.0):
    return tuple(a * math.exp(-math.pi) / (s + 2) - 3 * b / ((s - 2) ** 2 + 9) - 120 * k / (s - 1) ** 6 for s in S)


def check(a=4.0, b=7.0, k=2.0):
    def f(t):
        return a * math.exp(-2 * t - math.pi) - b * math.exp(2 * t) * math.sin(3 * t) - k * t ** 5 * math.exp(t)

    return tuple(transform(f, s) for s in S)
