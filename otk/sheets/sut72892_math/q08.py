"""ข้อ 8–9 — ∫₀^u 1/√(R² − x²) dx (R = 2) = arcsin(u/R); ข้อ 8 (u = √2): π/4.

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0, "u": math.sqrt(2)}
ANSWER = math.pi / 4
VARIANTS = [{"u": 1.0}, {"R": 3.0}, {"R": 1.0, "u": 0.5}]


def solve(R=2.0, u=math.sqrt(2)):
    return math.asin(u / R)


def check(R=2.0, u=math.sqrt(2)):
    return gauss(lambda x: 1 / math.sqrt(R * R - x * x), 0.0, u)
