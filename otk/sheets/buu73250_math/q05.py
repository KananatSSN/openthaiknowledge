"""ข้อ 5 — x y′ − k y = x^{k+2}eˣ (k = 4): (y/xᵏ)′ = x eˣ, so y = xᵏ((x − 1)eˣ + C) = x⁴(x − 1)eˣ + Cx⁴.

The answer is the coefficients of (x^{k+1}eˣ, xᵏeˣ) in y_p: (1, −1). ``check`` integrates with RK4 and fits
{x^{k+1}eˣ, xᵏeˣ, xᵏ}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 4, "c": 1.0}
ANSWER = (1.0, -1.0)
VARIANTS = [{"k": 1, "c": 2.0}, {"k": 2}, {"k": 3, "c": -1.0}]
TOL = 1e-6


def solve(k=4, c=1.0):
    """c scales the forcing: y_p = c xᵏ(x − 1)eˣ."""
    return (c, -c)


def check(k=4, c=1.0):
    xs = sample(1.0, 2.0, 12)
    ys = trajectory(lambda x, s: [(k * s[0] + c * x ** (k + 2) * math.exp(x)) / x], 1.0, [0.3], xs)
    return project(xs, ys, [lambda x: x ** (k + 1) * math.exp(x), lambda x: x ** k * math.exp(x), lambda x: x ** k])[:2]
