"""ข้อ 10 — x² y′ = x² + k x y (k = 5): y′ = 1 + k(y/x) depends on y/x only, so เป็นสมการเอกพันธ์; with v = y/x,
x v′ = 1 + (k − 1)v, so y = Cxᵏ − x/(k − 1) = Cx⁵ − x/4.

The answer is (homogeneous, coefficient of x) = (True, −1/4). ``check`` tests f(tx, ty) = f(x, y) numerically and fits an
RK4 solution on {xᵏ, x}.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 5.0}
ANSWER = (True, -0.25)
VARIANTS = [{"k": 2.0}, {"k": 3.0}, {"k": -1.0}]
TOL = 1e-7


def _f(k, x, y):
    return (x * x + k * x * y) / (x * x)


def solve(k=5.0):
    return (True, -1 / (k - 1))


def check(k=5.0):
    homogeneous = all(abs(_f(k, 2.5 * x, 2.5 * y) - _f(k, x, y)) < 1e-12 for x, y in ((1.0, 0.3), (-0.7, 1.2)))
    xs = sample(1.0, 1.5)
    ys = trajectory(lambda x, s: [_f(k, x, s[0])], 1.0, [0.4], xs)
    return (homogeneous, project(xs, ys, [lambda x: x ** k, lambda x: x])[1])
