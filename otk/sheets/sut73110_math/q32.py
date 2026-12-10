"""ข้อ 32 — y″ + 2y′ + y = F e^{mx}, y(x₀) = y₀, y′(x₀) = v₀ (F = 9, m = 2, x₀ = 1/2, y₀ = 2e^{−1/2} + e, v₀ = 2e).

Double root −1: y = (c₁ + c₂x)e^{−x} + A e^{mx}, A = F/(m + 1)² = 1. Matching the data at x₀ gives
c₁ = 1, c₂ = 2: y = (2x + 1)e^{−x} + e^{2x}. The answer is the coefficients of (e^{−x}, x e^{−x}, e^{mx}):
(1, 2, 1). ``check`` integrates with RK4 and fits.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"F": 9.0, "m": 2.0, "x0": 0.5, "y0": 2 * math.exp(-0.5) + math.e, "v0": 2 * math.e}
ANSWER = (1.0, 2.0, 1.0)
VARIANTS = [{"F": 4.0}, {"x0": 0.0, "y0": 2.0, "v0": 3.0}, {"m": 1.0, "y0": 1.0}]
TOL = 1e-7


def solve(F=9.0, m=2.0, x0=0.5, y0=2 * math.exp(-0.5) + math.e, v0=2 * math.e):
    a = F / (m + 1) ** 2
    # w = (y − A e^{mx}) e^{x} = c₁ + c₂x, and w′ = (y′ + y − A(m + 1)e^{mx}) e^{x}
    w0 = (y0 - a * math.exp(m * x0)) * math.exp(x0)
    c2 = (v0 + y0 - a * (m + 1) * math.exp(m * x0)) * math.exp(x0)
    return (w0 - c2 * x0, c2, a)


def check(F=9.0, m=2.0, x0=0.5, y0=2 * math.exp(-0.5) + math.e, v0=2 * math.e):
    xs = sample(x0, x0 + 1.0)
    ys = trajectory(lambda x, s: [s[1], F * math.exp(m * x) - 2 * s[1] - s[0]], x0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.exp(-x), lambda x: x * math.exp(-x), lambda x: math.exp(m * x)])
