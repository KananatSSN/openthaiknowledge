"""ข้อ 36–39 — Ω = ∫_{−a}^0 ∫_0^{√(a²−x²)} ∫_{√(x²+y²)}^{√(2a²−x²−y²)} z/√(x²+y²+z²) dz dy dx (a = 3). ข้อ 36: ภาพฉาย R ในพิกัดเชิงขั้ว.

x ≤ 0 and y ≥ 0: π/2 ≤ θ ≤ π, 0 ≤ r ≤ a. The answer is (θ₁, θ₂, r_max) = (π/2, π, 3).
``check`` samples the shadow (angles rounded to multiples of π/4) and its boundary circle.
"""

import math

from ._quarter import shadow_extremes

PARAMS = {"a": 3.0}
ANSWER = (math.pi / 2, math.pi, 3.0)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 5.0}]
TOL = 1e-9


def solve(a=3.0):
    return (math.pi / 2, math.pi, a)


def check(a=3.0):
    return shadow_extremes(a)
