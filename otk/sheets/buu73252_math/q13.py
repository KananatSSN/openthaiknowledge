"""ข้อ 13 — xy − y′ = k y³e^{−x²} (k = 1), Bernoulli: v = y⁻² gives v′ + 2xv = 2k e^{−x²}, so v e^{x²} = 2kx + C and
y² = e^{x²}/(2x + C). The answer is the coefficient 2k of x in e^{x²}/y²: 2.

``check`` integrates with RK4 and fits e^{x²}/y² on {x, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 1.0}
ANSWER = 2.0
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-7


def solve(k=1.0):
    return 2 * k


def check(k=1.0):
    xs = sample(0.0, 0.8)
    ys = trajectory(lambda x, s: [x * s[0] - k * s[0] ** 3 * math.exp(-x * x)], 0.0, [0.5], xs)
    return project(xs, [math.exp(x * x) / y ** 2 for x, y in zip(xs, ys)], [lambda x: x, lambda x: 1.0])[0]
