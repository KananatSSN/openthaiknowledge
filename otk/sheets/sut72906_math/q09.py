"""ข้อ 9 — ∫₀^u k cos²x dx (k = 16, u = π/4) = k(u/2 + sin(2u)/4) = 2π + 4.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"k": 16.0, "u": math.pi / 4}
ANSWER = 2 * math.pi + 4
VARIANTS = [{"k": 4.0}, {"u": math.pi / 2}, {"k": 8.0, "u": 1.0}]


def solve(k=16.0, u=math.pi / 4):
    return k * (u / 2 + math.sin(2 * u) / 4)


def check(k=16.0, u=math.pi / 4):
    return gauss(lambda x: k * math.cos(x) ** 2, 0.0, u)
