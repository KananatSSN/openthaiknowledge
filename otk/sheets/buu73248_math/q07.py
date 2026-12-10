"""ข้อ 7 — 2x²y″ + 3xy′ − y = 0, y₁ = √x, y₂ = 1/x, y(1) = y₀, y′(1) = v₀ (0, 1): a + b = y₀, a/2 − b = v₀, so
a = 2(y₀ + v₀)/3, b = y₀ − a: y = (2/3)(√x − 1/x). The answer is (a, b) = (2/3, −2/3).

``check`` integrates the equation with RK4 and fits {√x, 1/x}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 0.0, "v0": 1.0}
ANSWER = (2 / 3, -2 / 3)
VARIANTS = [{"y0": 1.0}, {"v0": 0.0}, {"y0": 2.0, "v0": -1.0}]
TOL = 1e-7


def solve(y0=0.0, v0=1.0):
    a = 2 * (y0 + v0) / 3
    return (a, y0 - a)


def check(y0=0.0, v0=1.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[1], (s[0] - 3 * x * s[1]) / (2 * x * x)], 1.0, [y0, v0], xs)
    return project(xs, ys, [lambda x: math.sqrt(x), lambda x: 1 / x])
