"""ข้อ 3 — ∫₀^{√c} ∫_{−√(c−x²)}^{√(c−x²)} e^{−(x²+y²)} dy dx, c = ln 2.

The region is the right half-disc of radius √c; in polar form
∫_{−π/2}^{π/2} ∫₀^{√c} e^{−ρ²} ρ dρ dθ = π(1 − e^{−c})/2, which is π/4 for c = ln 2.

``check`` integrates in Cartesian form, with x = √c sin u and y = s√(c − x²) so the
integrand is smooth for Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"c": math.log(2)}
ANSWER = math.pi / 4
VARIANTS = [{"c": 1.0}, {"c": math.log(3)}, {"c": 0.5}]


def solve(c=math.log(2)):
    return math.pi * (1 - math.exp(-c)) / 2


def check(c=math.log(2)):
    a = math.sqrt(c)

    def f(u, s):
        x = a * math.sin(u)
        half = math.sqrt(c - x * x)
        y = s * half
        return math.exp(-(x * x + y * y)) * half * a * math.cos(u)

    return gauss2(f, 0.0, math.pi / 2, lambda u: -1.0, lambda u: 1.0)
