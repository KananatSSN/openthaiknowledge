"""ข้อ 7 — W(xᵃ, xᵇ) (a = 1, b = −3) = (b − a)x^{a+b−1} = −4x⁻³. The answer is (coefficient, power) = (−4, −3).

``check`` takes finite-difference Wronskians at x = 1 and 2 and reads the power from their ratio.
"""

import math

from ._pair import wronskian_numeric

PARAMS = {"a": 1.0, "b": -3.0}
ANSWER = (-4.0, -3.0)
VARIANTS = [{"a": 2.0}, {"b": -1.0}, {"a": 0.5, "b": 3.0}]
TOL = 1e-6


def solve(a=1.0, b=-3.0):
    return (b - a, a + b - 1)


def check(a=1.0, b=-3.0):
    w1, w2 = wronskian_numeric(a, b, 1.0), wronskian_numeric(a, b, 2.0)
    return (w1, math.log(w2 / w1) / math.log(2.0))
