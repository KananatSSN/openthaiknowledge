"""ข้อ 2.1 (digest 11) — ∫₁ᵇ(√x + 1)²/√x dx (b = 4): with u = √x it is 2∫₁^{√b}(u + 1)²du = (2/3)((√b + 1)³ − 8) = 38/3.

The answer is the integral. ``check`` integrates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0}
ANSWER = 38 / 3
VARIANTS = [{"b": 9.0}, {"b": 1.0}, {"b": 2.0}]
TOL = 1e-10


def solve(b=4.0):
    return 2 / 3 * ((math.sqrt(b) + 1) ** 3 - 8)


def check(b=4.0):
    return gauss(lambda x: (math.sqrt(x) + 1) ** 2 / math.sqrt(x), 1.0, b)
