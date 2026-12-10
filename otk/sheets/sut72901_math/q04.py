"""ข้อ 4 — ∫₀^u 1/√(1 − x²) dx (u = 1) = arcsin u = π/2. ``check`` integrates after x = sin z (Gauss–Legendre on z)."""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"u": 1.0}
ANSWER = math.pi / 2
VARIANTS = [{"u": 0.5}, {"u": math.sqrt(3) / 2}, {"u": -1.0}]
TOL = 1e-7  # bisection for z₁ near π/2, where sin is flat, is good to about 1e-8


def solve(u=1.0):
    return math.asin(u)


def check(u=1.0):
    # x = sin z: dx/√(1 − x²) = dz; integrate the Jacobian ratio on z ∈ [0, z₁], z₁ found by bisection
    lo, hi = -math.pi / 2, math.pi / 2
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if math.sin(mid) < u else (lo, mid)
    z1 = (lo + hi) / 2
    return gauss(lambda z: math.cos(z) / max(math.sqrt(1 - math.sin(z) ** 2), 1e-300), 0.0, z1)
