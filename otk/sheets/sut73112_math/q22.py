"""ข้อ 22 — y″ + p y′ + q y = k e^{mx} (รากซ้ำ ρ = −p/2), y(0) = y₀, y′(0) = v₀ (p = −2, q = 1, k = 2, m = 2, y₀ = 3, v₀ = 2).

Y(s)(s − ρ)² = k/(s − m) + (s + p)y₀ + v₀ gives y = (c₁ + c₂x)e^{ρx} + A e^{mx}, A = k/(m² + pm + q),
c₁ = y₀ − A, c₂ = v₀ − ρc₁ − mA. The answer is the coefficients of (e^{ρx}, x e^{ρx}, e^{mx}):
(1, −3, 2), i.e. y = (1 − 3x + 2eˣ)eˣ. ``check`` integrates with RK4 and fits.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"p": -2.0, "k": 2.0, "m": 2.0, "y0": 3.0, "v0": 2.0}
ANSWER = (1.0, -3.0, 2.0)
VARIANTS = [{"k": 1.0}, {"p": 2.0, "m": 1.0}, {"y0": 0.0, "v0": 1.0, "m": -1.0}]
TOL = 1e-7


def solve(p=-2.0, k=2.0, m=2.0, y0=3.0, v0=2.0):
    rho = -p / 2
    a = k / (m - rho) ** 2
    c1 = y0 - a
    return (c1, v0 - rho * c1 - m * a, a)


def check(p=-2.0, k=2.0, m=2.0, y0=3.0, v0=2.0):
    q, rho = p * p / 4, -p / 2
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [s[1], k * math.exp(m * x) - p * s[1] - q * s[0]], 0.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.exp(rho * x), lambda x: x * math.exp(rho * x), lambda x: math.exp(m * x)])
