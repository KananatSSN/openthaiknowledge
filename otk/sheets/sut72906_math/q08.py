"""ข้อ 8 — ∫₀^u (eˣ + 2x)/(eˣ + x²) dx (u = 1) = ln(eᵘ + u²) = ln(1 + e).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = math.log(1 + math.e)
VARIANTS = [{"u": 2.0}, {"u": 0.5}, {"u": -1.0}]


def solve(u=1.0):
    return math.log(math.exp(u) + u * u)


def check(u=1.0):
    return gauss(lambda x: (math.exp(x) + 2 * x) / (math.exp(x) + x * x), 0.0, u)
