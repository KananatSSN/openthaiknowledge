"""ข้อ 15 — y″ − 2y′ + y = eᵗ, y(0) = y₀, y′(0) = v₀ (−2, −3) by Laplace: (s − 1)²Y = 1/(s − 1) + y₀s + v₀ − 2y₀,
Y = 1/(s − 1)³ + y₀/(s − 1) + (v₀ − y₀)/(s − 1)², so y = (t²/2 + (v₀ − y₀)t + y₀)eᵗ = (t²/2 − t − 2)eᵗ.

The answer is the coefficients of (t²eᵗ, teᵗ, eᵗ): (1/2, −1, −2). ``check`` integrates with RK4 and fits them.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": -2.0, "v0": -3.0}
ANSWER = (0.5, -1.0, -2.0)
VARIANTS = [{"y0": 0.0}, {"v0": 1.0}, {"y0": 1.0, "v0": 1.0}]
TOL = 1e-7


def solve(y0=-2.0, v0=-3.0):
    return (0.5, v0 - y0, y0)


def check(y0=-2.0, v0=-3.0):
    ts = sample(0.0, 1.5)
    ys = trajectory(lambda t, s: [s[1], math.exp(t) + 2 * s[1] - s[0]], 0.0, [y0, v0], ts)
    return project(ts, ys, [lambda t: t * t * math.exp(t), lambda t: t * math.exp(t), lambda t: math.exp(t)])
