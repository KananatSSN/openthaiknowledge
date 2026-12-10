"""ข้อ 38 — ขอบเขตในพิกัดทรงกลม: π/2 ≤ θ ≤ π, 0 ≤ φ ≤ π/4 (the cone z = r), 0 ≤ ρ ≤ a√2 = 3√2.

The answer is (θ₁, θ₂, φ_max, ρ_max). ``check`` samples θ, reads φ at a point of the cone and ρ at a
point of the sphere.
"""

import math

from ._quarter import shadow_extremes

PARAMS = {"a": 3.0}
ANSWER = (math.pi / 2, math.pi, math.pi / 4, 3 * math.sqrt(2))
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 5.0}]
TOL = 1e-9


def solve(a=3.0):
    return (math.pi / 2, math.pi, math.pi / 4, a * math.sqrt(2))


def check(a=3.0):
    t1, t2, _ = shadow_extremes(a)
    r = 0.4 * a
    phi = math.atan2(r, r)                          # a point (r, z = r) of the cone
    x, y = -0.5 * a, 0.3 * a                        # a point of the sphere above (x, y)
    rho = math.sqrt(x * x + y * y + (2 * a * a - x * x - y * y))
    return (t1, t2, phi, rho)
