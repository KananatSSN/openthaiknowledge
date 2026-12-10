"""ข้อ 10 — L⁻¹{a/s⁴ + b/s − c/(s − r)²} (a = 2, b = 6, c = 1, r = 1) = a t³/6 + b − c t e^{rt} = t³/3 + 6 − teᵗ.

The answer is f at t = 0.5, 1, 2. ``check`` inverts by the Talbot contour (buu73255 ``_lap``).
"""

import math

from otk.sheets.buu73255_math._lap import talbot

PARAMS = {"a": 2.0, "b": 6.0, "c": 1.0, "r": 1.0}
T = (0.5, 1.0, 2.0)
ANSWER = tuple(t ** 3 / 3 + 6 - t * math.exp(t) for t in T)
VARIANTS = [{"a": 6.0}, {"r": -2.0}, {"c": -3.0, "b": 0.0}]
TOL = 1e-6


def solve(a=2.0, b=6.0, c=1.0, r=1.0):
    return tuple(a * t ** 3 / 6 + b - c * t * math.exp(r * t) for t in T)


def check(a=2.0, b=6.0, c=1.0, r=1.0):
    return tuple(talbot(lambda s: a / s ** 4 + b / s - c / (s - r) ** 2, t) for t in T)
