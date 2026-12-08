"""ข้อ 37 — รูปทรงกระบอก: θ from π/2 to π, r ≤ a, z from r to √(2a² − r²), integrand z/√(r² + z²)·r.

What separates the options is the θ range: the answer is (θ₁, θ₂) = (π/2, π). ``check`` samples it.
"""

import math

from ._quarter import shadow_extremes

PARAMS = {"a": 3.0}
ANSWER = (math.pi / 2, math.pi)
VARIANTS = [{"a": 1.0}, {"a": 2.0}, {"a": 5.0}]
TOL = 1e-9


def solve(a=3.0):
    return (math.pi / 2, math.pi)


def check(a=3.0):
    return shadow_extremes(a)[:2]
