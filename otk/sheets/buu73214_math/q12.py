"""ข้อ 12 — ∫₀² f for f = 1 − eˣ on [−2, 1), 3x² + 1 for x > 1: ∫₀¹(1 − eˣ) + ∫₁²(3x² + 1) = (2 − e) + 8 = 10 − e.

The answer is 10 − e. ``check`` integrates each piece by Gauss quadrature, splitting at the break c = 1.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"c": 1.0, "b": 2.0}
ANSWER = 10 - math.e
VARIANTS = [{"c": 0.5}, {"b": 3.0}, {"c": 1.5, "b": 2.5}]
TOL = 1e-10


def solve(c=1.0, b=2.0):
    return (c - (math.exp(c) - 1)) + (b ** 3 - c ** 3 + b - c)


def check(c=1.0, b=2.0):
    return gauss(lambda x: 1 - math.exp(x), 0.0, c) + gauss(lambda x: 3 * x * x + 1, c, b)
