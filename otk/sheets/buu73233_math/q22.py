"""ข้อ 22 — G the upper half of the shell a ≤ ρ ≤ b (a = 1, b = 3): ∭ρ dV = ∫₀^{2π}∫₀^{π/2}∫ₐᵇ ρ·ρ² sin φ dρ dφ dθ
= 2π·1·(b⁴ − a⁴)/4 = 40π.

The answer is 40π. ``check`` integrates in cylindrical coordinates (r, z) by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 1.0, "b": 3.0}
ANSWER = 40 * math.pi
VARIANTS = [{"a": 0.0}, {"b": 2.0}, {"a": 2.0, "b": 4.0}]
TOL = 1e-6


def solve(a=1.0, b=3.0):
    return 2 * math.pi * (b ** 4 - a ** 4) / 4


def check(a=1.0, b=3.0):
    def ring(z):
        inner = math.sqrt(max(a * a - z * z, 0.0))
        outer = math.sqrt(b * b - z * z)
        return 2 * math.pi * gauss(lambda r: math.hypot(r, z) * r, inner, outer, 48)

    if a > 0:
        return gauss(ring, 0.0, a, 48) + gauss(ring, a, b, 48)
    return gauss(ring, 0.0, b, 64)
