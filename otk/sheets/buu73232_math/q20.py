"""ข้อ 20 — y′ = 3x² + 2x + 1 through (0, y₀) (y₀ = 2560): y = x³ + x² + x + y₀.

The answer is the coefficients on (x³, x², x, 1). ``check`` integrates the slope with Gauss quadrature from 0 and fits
(``project``).
"""

from otk.sheets._shared.calculus import gauss, project, sample

PARAMS = {"y0": 2560.0}
ANSWER = (1.0, 1.0, 1.0, 2560.0)
VARIANTS = [{"y0": 0.0}, {"y0": -3.0}, {"y0": 7.5}]
TOL = 1e-8


def solve(y0=2560.0):
    return (1.0, 1.0, 1.0, y0)


def check(y0=2560.0):
    xs = sample(-2.0, 2.0)
    ys = [y0 + gauss(lambda t: 3 * t * t + 2 * t + 1, 0.0, x) for x in xs]
    return project(xs, ys, [lambda x: x ** 3, lambda x: x * x, lambda x: x, lambda x: 1.0])
