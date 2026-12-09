"""ข้อ 1 — y′ + a y² cos x = 0, y(0) = y₀ (a = 1, y₀ = 1): dy/y² = −a cos x dx, so 1/y = a sin x + C, C = 1/y₀.

General y = 1/(a sin x + C) (and y = 0); particular y = 1/(1 + sin x). The answer is (a, C) = (1, 1), the
coefficients of (sin x, 1) in 1/y. ``check`` integrates with RK4 and fits 1/y on {sin x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 1.0, "y0": 1.0}
ANSWER = (1.0, 1.0)
VARIANTS = [{"a": 2.0}, {"y0": 0.5}, {"a": 0.5, "y0": 2.0}]
TOL = 1e-7


def solve(a=1.0, y0=1.0):
    return (a, 1 / y0)


def check(a=1.0, y0=1.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [-a * s[0] ** 2 * math.cos(x)], 0.0, [y0], xs)
    return project(xs, [1 / y for y in ys], [lambda x: math.sin(x), lambda x: 1.0])
