"""ข้อ 32 — y″ − k²y = F cos(kx), y(0) = y₀, y′(0) = v₀ (k = 2, F = 8, y₀ = 2, v₀ = 2), by Laplace.

y_p = A cos kx, A = −F/(2k²) = −1; y = c₁ cosh kx + c₂ sinh kx + A cos kx with c₁ = y₀ − A = 3,
c₂ = v₀/k = 1. The answer is the coefficients of (cosh 2x, sinh 2x, cos 2x): (3, 1, −1).
``check`` integrates with RK4 and fits.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 2.0, "F": 8.0, "y0": 2.0, "v0": 2.0}
ANSWER = (3.0, 1.0, -1.0)
VARIANTS = [{"F": 4.0}, {"k": 1.0}, {"y0": 0.0, "v0": -2.0}]
TOL = 1e-7


def solve(k=2.0, F=8.0, y0=2.0, v0=2.0):
    a = -F / (2 * k * k)
    return (y0 - a, v0 / k, a)


def check(k=2.0, F=8.0, y0=2.0, v0=2.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [s[1], F * math.cos(k * x) + k * k * s[0]], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.cosh(k * x), lambda x: math.sinh(k * x), lambda x: math.cos(k * x)])
