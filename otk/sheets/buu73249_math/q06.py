"""ข้อ 6 — x y′ + y = k x y³ (k = 1/2), Bernoulli: v = y⁻² gives v′ − 2v/x = −2k, so v = 2k x + C x², y² = 1/(2kx + Cx²).

The answer is the coefficient 2k of x in 1/y²: 1. ``check`` integrates with RK4 and fits 1/y² on {x, x²}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 0.5}
ANSWER = 1.0
VARIANTS = [{"k": 1.0}, {"k": 0.25}, {"k": -0.5}]
TOL = 1e-7


def solve(k=0.5):
    return 2 * k


def check(k=0.5):
    xs = sample(1.0, 1.5)
    ys = trajectory(lambda x, s: [(k * x * s[0] ** 3 - s[0]) / x], 1.0, [0.6], xs)
    return project(xs, [1 / y ** 2 for y in ys], [lambda x: x, lambda x: x * x])[0]
