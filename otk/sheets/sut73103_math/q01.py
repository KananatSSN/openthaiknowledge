"""ข้อ 1 — ∫₀^a ∫₀^b e^{y−x} dx dy (a = ln 3, b = ln 2) = (eᵃ − 1)(1 − e^{−b}) = 2·½ = 1.

``check`` integrates numerically (Gauss–Legendre) in the printed order.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"a": math.log(3), "b": math.log(2)}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"b": 2.0}, {"a": 0.5, "b": 0.3}]


def solve(a=math.log(3), b=math.log(2)):
    return (math.exp(a) - 1) * (1 - math.exp(-b))


def check(a=math.log(3), b=math.log(2)):
    return gauss2(lambda y, x: math.exp(y - x), 0.0, a, lambda y: 0.0, lambda y: b)
