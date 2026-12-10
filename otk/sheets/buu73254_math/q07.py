"""ข้อ 7 — L{a e^{−3t+1} − b e^{2t}cos t − k t²eᵗ} (a = 2, b = 7, k = 5) from the table:
a·e/(s + 3) − b(s − 2)/((s − 2)² + 1) − 2k/(s − 1)³.

The answer is F at s = 4, 5, 6. ``check`` integrates numerically (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import transform

PARAMS = {"a": 2.0, "b": 7.0, "k": 5.0}
S = (4.0, 5.0, 6.0)
ANSWER = tuple(2 * math.e / (s + 3) - 7 * (s - 2) / ((s - 2) ** 2 + 1) - 10 / (s - 1) ** 3 for s in S)
VARIANTS = [{"a": -1.0}, {"b": 0.0}, {"k": 1.0, "a": 3.0}]
TOL = 1e-8


def solve(a=2.0, b=7.0, k=5.0):
    return tuple(a * math.e / (s + 3) - b * (s - 2) / ((s - 2) ** 2 + 1) - 2 * k / (s - 1) ** 3 for s in S)


def check(a=2.0, b=7.0, k=5.0):
    def f(t):
        return a * math.exp(-3 * t + 1) - b * math.exp(2 * t) * math.cos(t) - k * t * t * math.exp(t)

    return tuple(transform(f, s) for s in S)
