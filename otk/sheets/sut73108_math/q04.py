"""ข้อ 4 — ค่า Ω = ∭ 1/√(x²+y²+z²) บนครึ่งบนของครึ่งลูกบอล y ≥ 0, z ≥ 0 รัศมี R = 2.

In spherical form Ω = ∫₀^π ∫₀^{π/2} ∫₀^R ρ sin φ dρ dφ dθ = π·1·R²/2 = 2π.
``check`` integrates in cylindrical coordinates (r, θ, z) with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"R": 2.0}
ANSWER = 2 * math.pi
VARIANTS = [{"R": 1.0}, {"R": 3.0}, {"R": 0.5}]
TOL = 1e-5  # the integrand's corner singularity limits Gauss–Legendre to ~1e-6


def solve(R=2.0):
    return math.pi * R * R / 2


def check(R=2.0):
    # θ contributes π; the (r, z) quarter-disc is mapped by r = ρ cos u, z = ρ sin u... done
    # in Cartesian (r, z) with z = t√(R² − r²) to keep the inner range fixed.
    def f(r, t):
        top = math.sqrt(max(R * R - r * r, 0.0))
        z = t * top
        return r / math.sqrt(r * r + z * z) * top if r > 0 else 0.0

    return math.pi * gauss2(f, 0.0, R, lambda r: 0.0, lambda r: 1.0, n=64)
