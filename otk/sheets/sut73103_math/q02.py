"""ข้อ 2 — ∫₀^{arctan c} ∫_{tan x}^{c} 1/(1 + y²) dy dx (c = √3; upper x limit π/3).

Reversing: 0 ≤ y ≤ c, 0 ≤ x ≤ arctan y gives ∫₀^c arctan y/(1 + y²) dy = (arctan c)²/2 = π²/18.
``check`` integrates in the printed order.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"c": math.sqrt(3)}
ANSWER = math.pi ** 2 / 18
VARIANTS = [{"c": 1.0}, {"c": 2.0}, {"c": 0.5}]


def solve(c=math.sqrt(3)):
    return math.atan(c) ** 2 / 2


def check(c=math.sqrt(3)):
    return gauss2(lambda x, y: 1 / (1 + y * y), 0.0, math.atan(c), lambda x: math.tan(x), lambda x: c)
