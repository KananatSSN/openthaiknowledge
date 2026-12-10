"""ข้อ 5 — ปริมาตรระหว่าง z = p(x²+y²) + b (บน) กับ z = x² + y² (ล่าง), p = 1/2, b = 1.

They meet where ρ² = b/(1 − p). In cylindrical coordinates the volume is
2π ∫₀^{ρ₀} (b − (1 − p)ρ²) ρ dρ = πb²/(2(1 − p)), which is π for p = 1/2, b = 1.

``check`` integrates the height difference in Cartesian form over the disc, with
x = ρ₀ sin u, y = s ρ₀ cos u (Gauss–Legendre).
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"p": 0.5, "b": 1.0}
ANSWER = math.pi
VARIANTS = [{"p": 0.25, "b": 1.0}, {"p": 0.5, "b": 2.0}, {"p": 0.0, "b": 3.0}]


def solve(p=0.5, b=1.0):
    return math.pi * b * b / (2 * (1 - p))


def check(p=0.5, b=1.0):
    r0 = math.sqrt(b / (1 - p))

    def f(u, s):
        half = r0 * math.cos(u)
        x, y = r0 * math.sin(u), s * half
        q = x * x + y * y
        return (p * q + b - q) * half * r0 * math.cos(u)

    return gauss2(f, -math.pi / 2, math.pi / 2, lambda u: -1.0, lambda u: 1.0)
