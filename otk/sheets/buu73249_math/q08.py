"""ข้อ 8 — x y″ − (x + k)y′ + k y = 0 (k = 1) with y₁ = eˣ: reduction of order gives the polynomial
y₂ = Σ_{j=0}^{k} (k!/j!) xʲ, here x + 1, so y = C₁eˣ + C₂(x + 1).

The answer is y₂'s coefficients from xᵏ down to 1: (1, 1). ``check`` integrates from y(1) = 1, y′(1) = 0 with RK4,
fits {eˣ, xᵏ, …, 1}, and scales the polynomial part to a leading 1.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1}
ANSWER = (1.0, 1.0)
VARIANTS = [{"k": 2}, {"k": 3}, {"k": 0}]
TOL = 1e-6


def solve(k=1):
    return tuple(math.factorial(k) / math.factorial(j) for j in range(k, -1, -1))


def check(k=1):
    xs = sample(1.0, 2.0, 14)
    ys = trajectory(lambda x, s: [s[1], ((x + k) * s[1] - k * s[0]) / x], 1.0, [1.0, 0.0], xs)
    basis = [lambda x: math.exp(x)] + [lambda x, j=j: x ** j for j in range(k, -1, -1)]
    coef = project(xs, ys, basis)[1:]
    return tuple(c / coef[0] for c in coef)
