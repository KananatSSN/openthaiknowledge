"""ข้อ 6 — y′ + (2/x)y = −k y²x² cos x (k = 1), Bernoulli: v = 1/y, (v/x²)′ = k cos x, v = x²(k sin x + C),
y = 1/(x²(sin x + C)). The answer is the coefficient k of x² sin x in 1/y: 1.

``check`` integrates with RK4 and fits 1/y on {x² sin x, x²}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = 1.0
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return k


def check(k=1.0):
    xs = sample(1.0, 1.6)
    ys = trajectory(lambda x, s: [-2 * s[0] / x - k * s[0] ** 2 * x * x * math.cos(x)], 1.0, [0.2], xs)
    return project(xs, [1 / y for y in ys], [lambda x: x * x * math.sin(x), lambda x: x * x])[0]
