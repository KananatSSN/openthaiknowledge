"""ข้อ 4 — ∫₀^u x eˣ dx (u = 2) = (u − 1)eᵘ + 1 = e² + 1.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 2.0}
ANSWER = math.e ** 2 + 1
VARIANTS = [{"u": 1.0}, {"u": 3.0}, {"u": -1.0}]


def solve(u=2.0):
    return (u - 1) * math.exp(u) + 1


def check(u=2.0):
    return gauss(lambda x: x * math.exp(x), 0.0, u)
