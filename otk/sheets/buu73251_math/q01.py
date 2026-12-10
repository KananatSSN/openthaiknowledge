"""ข้อ 1 — y′ = x e^{y + x²}, y(0) = y₀ (y₀ = 0): e^{−y}dy = x e^{x²}dx, −e^{−y} = e^{x²}/2 + C, C = −e^{−y₀} − 1/2, so
e^{−y} = (3 − e^{x²})/2 and y = −ln((3 − e^{x²})/2).

The answer is (A, B) in e^{−y} = A + B e^{x²}: (3/2, −1/2). ``check`` integrates with RK4 and fits e^{−y} on {1, e^{x²}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": 0.0}
ANSWER = (1.5, -0.5)
VARIANTS = [{"y0": -1.0}, {"y0": -0.5}, {"y0": -2.0}]
TOL = 1e-7


def solve(y0=0.0):
    return (math.exp(-y0) + 0.5, -0.5)


def check(y0=0.0):
    xs = sample(0.0, 0.6)
    ys = trajectory(lambda x, s: [x * math.exp(s[0] + x * x)], 0.0, [y0], xs)
    return project(xs, [math.exp(-y) for y in ys], [lambda x: 1.0, lambda x: math.exp(x * x)])
