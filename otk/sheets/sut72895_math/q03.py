"""ข้อ 3 — ∫_{−a}^{a} cos²x dx (a = π/4) = a + sin(2a)/2 = (π + 2)/4.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": math.pi / 4}
ANSWER = (math.pi + 2) / 4
VARIANTS = [{"a": math.pi / 2}, {"a": math.pi / 6}, {"a": 1.0}]


def solve(a=math.pi / 4):
    return a + math.sin(2 * a) / 2


def check(a=math.pi / 4):
    return gauss(lambda x: math.cos(x) ** 2, -a, a)
