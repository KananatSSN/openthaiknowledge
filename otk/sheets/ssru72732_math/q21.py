"""ข้อ 6.4 (digest 21) — ∫₀^{√2}∫_x^{√(4−x²)}√(x² + y²)dy dx: the sector π/4 ≤ θ ≤ π/2 of the disc r ≤ R (R = 2):
∫_{π/4}^{π/2}∫₀^R r·r dr dθ = (π/4)(R³/3) = 2π/3.

The answer is the integral. ``check`` integrates in Cartesian coordinates by Gauss quadrature.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 2.0}
ANSWER = 2 * math.pi / 3
VARIANTS = [{"R": 1.0}, {"R": 3.0}, {"R": 0.5}]
TOL = 1e-8


def solve(R=2.0):
    return math.pi / 4 * R ** 3 / 3


def check(R=2.0):
    return gauss(lambda x: gauss(lambda y: math.hypot(x, y), x, math.sqrt(R * R - x * x), 48), 0.0, R / math.sqrt(2), 48)
