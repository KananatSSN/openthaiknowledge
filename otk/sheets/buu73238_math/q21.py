"""ข้อ 21 — above the xy-plane, below z = x² + y², inside x² + y² = R² (R = 3): ∫₀^{2π}∫₀^R r²·r dr dθ = πR⁴/2 = 81π/2.

The answer is 81π/2. ``check`` integrates in Cartesian coordinates by Gauss quadrature (x = R sin u).
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 3.0}
ANSWER = 81 * math.pi / 2
VARIANTS = [{"R": 1.0}, {"R": 2.0}, {"R": 0.5}]
TOL = 1e-8


def solve(R=3.0):
    return math.pi * R ** 4 / 2


def check(R=3.0):
    def row(x):
        w = math.sqrt(max(R * R - x * x, 0.0))
        return gauss(lambda y: x * x + y * y, -w, w)

    return gauss(lambda u: row(R * math.sin(u)) * R * math.cos(u), -math.pi / 2, math.pi / 2, 64)
