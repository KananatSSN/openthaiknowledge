"""ข้อ 10 — ∫₀^u √(R² − x²) dx (R = 4, u = 2√2) = (u√(R² − u²) + R² arcsin(u/R))/2 = 2π + 4.

``check`` integrates numerically with Gauss–Legendre after x = R sin θ.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 4.0, "u": 2 * math.sqrt(2)}
ANSWER = 2 * math.pi + 4
VARIANTS = [{"u": 4.0}, {"R": 3.0}, {"R": 2.0, "u": 1.0}]


def solve(R=4.0, u=2 * math.sqrt(2)):
    return (u * math.sqrt(R * R - u * u) + R * R * math.asin(u / R)) / 2


def check(R=4.0, u=2 * math.sqrt(2)):
    return gauss(lambda x: R * math.cos(x) * R * math.cos(x), 0.0, math.asin(u / R))
