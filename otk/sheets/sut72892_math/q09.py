"""ข้อ 9 — ∫₀¹ 1/√(4 − x²) dx = arcsin(1/2) = π/6 (ข้อ 8's family).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0, "u": 1.0}
ANSWER = math.pi / 6
VARIANTS = [{"u": math.sqrt(2)}, {"R": 3.0}, {"R": 1.0, "u": 0.5}]


def solve(R=2.0, u=1.0):
    return math.asin(u / R)


def check(R=2.0, u=1.0):
    return gauss(lambda x: 1 / math.sqrt(R * R - x * x), 0.0, u)
