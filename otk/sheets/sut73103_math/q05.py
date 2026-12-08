"""ข้อ 5 — ∫₀^{m√c} ∫_{y/m}^{√c} e^{x²} dx dy (m = 2, c = ln 3).

Reversed: ∫₀^{√c} m x e^{x²} dx = (m/2)(e^c − 1) = 2. ``check`` integrates in the printed order.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"m": 2.0, "c": math.log(3)}
ANSWER = 2.0
VARIANTS = [{"m": 3.0}, {"c": 1.0}, {"m": 1.0, "c": 0.5}]


def solve(m=2.0, c=math.log(3)):
    return m / 2 * (math.exp(c) - 1)


def check(m=2.0, c=math.log(3)):
    r = math.sqrt(c)
    return gauss2(lambda y, x: math.exp(x * x), 0.0, m * r, lambda y: y / m, lambda y: r)
