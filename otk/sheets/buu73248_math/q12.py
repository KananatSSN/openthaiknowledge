"""ข้อ 12 — y″ − 4y′ + 4y = a x² + b (a = 6, b = 2): y_p = Ax² + Bx + C with 4A = a, 4B − 8A = 0, 2A − 4B + 4C = b:
(3/2, 3, 11/4); y = (C₁ + C₂x)e^{2x} + (3/2)x² + 3x + 11/4. The answer is (A, B, C).

``check`` integrates from zero data with RK4 and fits {x², x, 1, e^{2x}, x e^{2x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 6.0, "b": 2.0}
ANSWER = (1.5, 3.0, 2.75)
VARIANTS = [{"a": 4.0}, {"b": 0.0}, {"a": -2.0, "b": 5.0}]
TOL = 1e-6


def solve(a=6.0, b=2.0):
    big_a = a / 4
    big_b = 2 * big_a
    return (big_a, big_b, (b - 2 * big_a + 4 * big_b) / 4)


def check(a=6.0, b=2.0):
    xs = sample(0.0, 1.0, 12)
    ys = trajectory(lambda x, s: [s[1], a * x * x + b + 4 * s[1] - 4 * s[0]], 0.0, [0.0, 0.0], xs)
    basis = [lambda x: x * x, lambda x: x, lambda x: 1.0, lambda x: math.exp(2 * x), lambda x: x * math.exp(2 * x)]
    return project(xs, ys, basis)[:3]
