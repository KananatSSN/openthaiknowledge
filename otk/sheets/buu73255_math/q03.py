"""ข้อ 3 — y″ + y′ − 2y = a e^{2x} + b (a = 2, b = 4) by undetermined coefficients: (4 + 2 − 2)A = a, −2B = b, so
y = c₁eˣ + c₂e^{−2x} + (1/2)e^{2x} − 2. The answer is (A, B) = (1/2, −2).

``check`` integrates from zero data with RK4 and fits {e^{2x}, 1, eˣ, e^{−2x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 2.0, "b": 4.0}
ANSWER = (0.5, -2.0)
VARIANTS = [{"a": 8.0}, {"b": -1.0}, {"a": -3.0, "b": 6.0}]
TOL = 1e-6


def solve(a=2.0, b=4.0):
    return (a / 4, -b / 2)


def check(a=2.0, b=4.0):
    xs = sample(0.0, 1.0, 12)
    ys = trajectory(lambda x, s: [s[1], a * math.exp(2 * x) + b - s[1] + 2 * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: math.exp(2 * x), lambda x: 1.0, lambda x: math.exp(x), lambda x: math.exp(-2 * x)]
    return project(xs, ys, basis)[:2]
