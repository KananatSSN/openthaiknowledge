"""ข้อ 8 — ∫₀^c ∫₀¹ x y e^{x y²} dy dx (c = ln 2) = ½∫₀^c (eˣ − 1) dx = (e^c − c − 1)/2 = (1 − ln 2)/2.

``check`` integrates numerically in the printed order.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"c": math.log(2)}
ANSWER = (1 - math.log(2)) / 2
VARIANTS = [{"c": 1.0}, {"c": 0.5}, {"c": 2.0}]


def solve(c=math.log(2)):
    return (math.exp(c) - c - 1) / 2


def check(c=math.log(2)):
    return gauss2(lambda x, y: x * y * math.exp(x * y * y), 0.0, c, lambda x: 0.0, lambda x: 1.0)
