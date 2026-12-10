"""ข้อ 3 — y′ = −1/(k x²) (k = 3) through (1, y₁) (y₁ = 0): y = 1/(k x) + C with C = y₁ − 1/k: y = 1/(3x) − 1/3.

The answer is the coefficients on (1/x, 1): (1/3, −1/3). ``check`` integrates with RK4 and fits.
"""

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"k": 3.0, "y1": 0.0}
ANSWER = (1 / 3, -1 / 3)
VARIANTS = [{"k": 1.0}, {"y1": 2.0}, {"k": -2.0, "y1": 1.0}]
TOL = 1e-8


def solve(k=3.0, y1=0.0):
    return (1 / k, y1 - 1 / k)


def check(k=3.0, y1=0.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [-1 / (k * x * x)], 1.0, [y1], xs)
    return project(xs, ys, [lambda x: 1 / x, lambda x: 1.0])
