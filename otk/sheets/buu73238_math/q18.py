"""ข้อ 18 — ∫₋₁¹∫₀^{√(1−x²)} cos(x² + y²)dy dx, the upper half disc: in polar coordinates ∫₀^π∫₀¹cos(r²) r dr dθ = π sin 1/2.

The answer is π sin(R²)/2 (R = 1). ``check`` integrates in Cartesian coordinates by Gauss quadrature (x = R sin u).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 1.0}
ANSWER = math.pi * math.sin(1) / 2
VARIANTS = [{"R": 0.5}, {"R": 1.5}, {"R": 2.0}]
TOL = 1e-7


def solve(R=1.0):
    return math.pi * math.sin(R * R) / 2


def check(R=1.0):
    def row(x):
        return gauss(lambda y: math.cos(x * x + y * y), 0.0, math.sqrt(max(R * R - x * x, 0.0)), 48)

    return gauss(lambda u: row(R * math.sin(u)) * R * math.cos(u), -math.pi / 2, math.pi / 2, 64)
