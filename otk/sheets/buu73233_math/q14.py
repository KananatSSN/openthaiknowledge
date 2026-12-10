"""ข้อ 14 — ∫₀^b∫₂⁴ x eʸ dx dy (b = 6) = (16/2 − 4/2)(e^b − 1) = 6(e⁶ − 1).

The answer is 6(e^b − 1). ``check`` integrates by Gauss quadrature in the other order.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 6.0}
ANSWER = 6 * (math.e ** 6 - 1)
VARIANTS = [{"b": 1.0}, {"b": 2.0}, {"b": 0.5}]
TOL = 1e-9


def solve(b=6.0):
    return 6 * (math.exp(b) - 1)


def check(b=6.0):
    return gauss(lambda x: gauss(lambda y: x * math.exp(y), 0.0, b), 2.0, 4.0)
