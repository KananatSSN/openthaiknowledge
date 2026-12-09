"""ข้อ 9 — eˣ − y y′ = 0, y(0) = y₀ (1): y²/2 = eˣ + C, so y² = 2eˣ + y₀² − 2 = 2eˣ − 1 and y = √(2eˣ − 1).

The answer is (A, B) in y² = A eˣ + B: (2, −1). ``check`` integrates with RK4 and fits y² on {eˣ, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 1.0}
ANSWER = (2.0, -1.0)
VARIANTS = [{"y0": 2.0}, {"y0": 3.0}, {"y0": -1.5}]
TOL = 1e-7


def solve(y0=1.0):
    return (2.0, y0 * y0 - 2)


def check(y0=1.0):
    xs = sample(0.0, 1.0)
    ys = trajectory(lambda x, s: [math.exp(x) / s[0]], 0.0, [y0], xs)
    return project(xs, [y * y for y in ys], [lambda x: math.exp(x), lambda x: 1.0])
