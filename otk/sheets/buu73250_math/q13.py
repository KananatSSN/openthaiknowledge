"""ข้อ 13 — y″ − 6y′ + 9y = a x² + b (a = 6, b = 2): y_p = Ax² + Bx + C with 9A = a, 9B − 12A = 0, 2A − 6B + 9C = b:
(2/3, 8/9, 2/3). The answer is (A, B, C).

``check`` integrates from zero data with RK4 and fits {x², x, 1, e^{3x}, x e^{3x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 6.0, "b": 2.0}
ANSWER = (2 / 3, 8 / 9, 2 / 3)
VARIANTS = [{"a": 9.0}, {"b": 0.0}, {"a": -3.0, "b": 4.0}]
TOL = 1e-6


def solve(a=6.0, b=2.0):
    big_a = a / 9
    big_b = 12 * big_a / 9
    return (big_a, big_b, (b - 2 * big_a + 6 * big_b) / 9)


def check(a=6.0, b=2.0):
    xs = sample(0.0, 0.8, 12)
    ys = trajectory(lambda x, s: [s[1], a * x * x + b + 6 * s[1] - 9 * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: x * x, lambda x: x, lambda x: 1.0, lambda x: math.exp(3 * x), lambda x: x * math.exp(3 * x)]
    return project(xs, ys, basis)[:3]
