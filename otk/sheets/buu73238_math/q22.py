"""ข้อ 22 — ∭(x² + y² + z²) over the first-octant eighth of the ball of radius R (R = 3): ∫₀^{π/2}∫₀^{π/2}∫₀^R ρ⁴ sin φ dρ dφ dθ
= (π/2)(R⁵/5) = 243π/10.

The answer is πR⁵/10. ``check`` integrates in cylindrical coordinates (r, z) by Gauss quadrature, r = √(R² − z²)·sin u.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"R": 3.0}
ANSWER = 243 * math.pi / 10
VARIANTS = [{"R": 1.0}, {"R": 2.0}, {"R": 0.5}]
TOL = 1e-8


def solve(R=3.0):
    return math.pi * R ** 5 / 10


def check(R=3.0):
    def disc(z):
        w = math.sqrt(R * R - z * z)
        return math.pi / 2 * gauss(lambda r: (r * r + z * z) * r, 0.0, w)

    return gauss(lambda u: disc(R * math.sin(u)) * R * math.cos(u), 0.0, math.pi / 2, 64)
