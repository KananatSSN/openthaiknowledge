"""ข้อ 10 — ∬_R 1/√(x² + y²) dA = ∫_{θ₁}^{θ₂}(k sin θ − R) dθ = 2k cos θ₁ − R(θ₂ − θ₁) = 8√3 − 8π/3.

``check`` integrates in Cartesian form, piecewise in x, with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss2

PARAMS = {"k": 8.0, "R": 4.0}
ANSWER = 8 * math.sqrt(3) - 8 * math.pi / 3
VARIANTS = [{"k": 10.0}, {"R": 2.0}, {"k": 6.0, "R": 3.0}]
TOL = 1e-6


def solve(k=8.0, R=4.0):
    t = math.asin(R / k)
    return 2 * k * math.cos(t) - R * (math.pi - 2 * t)


def check(k=8.0, R=4.0):
    h = k / 2
    yi = R * R / k
    xi = math.sqrt(R * R - yi * yi)

    def f(x, y):
        return 1 / math.hypot(x, y)

    def top(x):
        return h + math.sqrt(max(h * h - x * x, 0.0))

    def low_outer(x):
        return h - math.sqrt(max(h * h - x * x, 0.0))

    total = gauss2(f, -xi, xi, lambda x: math.sqrt(R * R - x * x), top, n=64)
    for a, b in ((-h, -xi), (xi, h)):
        # x = ±h ∓ … : substitute x = h sin u to soften the square-root end
        ua, ub = math.asin(a / h), math.asin(b / h)
        total += gauss2(lambda u, y: f(h * math.sin(u), y) * h * math.cos(u), ua, ub,
                        lambda u: low_outer(h * math.sin(u)), lambda u: top(h * math.sin(u)), n=64)
    return total
