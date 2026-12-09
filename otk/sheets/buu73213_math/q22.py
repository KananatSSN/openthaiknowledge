"""ข้อ 22 — f = a x² + b x (x < 0), 1 − eˣ (0 ≤ x ≤ 1), (x + 1)/(2 + cos x) (x > 1), a = 3, b = −2: ∫₋₁¹ f
= (a/3 − b/2) + (2 − e) = 2 + 2 − e = 4 − e (the third piece lies outside [−1, 1]).

The answer is 4 − e. ``check`` integrates the piecewise f by Gauss quadrature on [−1, 0] and [0, 1].
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 3.0, "b": -2.0}
ANSWER = 4 - math.e
VARIANTS = [{"a": 0.0}, {"b": 4.0}, {"a": -6.0, "b": 1.0}]
TOL = 1e-10


def solve(a=3.0, b=-2.0):
    return a / 3 - b / 2 + 2 - math.e


def check(a=3.0, b=-2.0):
    def f(x):
        if x < 0:
            return a * x * x + b * x
        if x <= 1:
            return 1 - math.exp(x)
        return (x + 1) / (2 + math.cos(x))

    return gauss(f, -1.0, 0.0) + gauss(f, 0.0, 1.0)
