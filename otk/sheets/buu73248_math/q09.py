"""ข้อ 9 — x²y″ + (2a + 1)xy′ + a²y = 0 (a = 1), y₁ = x^{−a}: a double root r = −a, y = (C₁ + C₂ ln x)x^{−a} = (C₁ + C₂ ln x)/x.

The answer is (double root, 1 for the ln x factor) = (−1, 1). ``check`` integrates from x = 1 with RK4, fits
{x^{−a}, x^{−a} ln x}, and checks the fit is exact by its residual.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 1.0}
ANSWER = (-1.0, 1.0)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": -1.0}]
TOL = 1e-9


def solve(a=1.0):
    # r(r − 1) + (2a + 1)r + a² = (r + a)²
    return (-a, 1.0)


def check(a=1.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[1], (-(2 * a + 1) * x * s[1] - a * a * s[0]) / (x * x)], 1.0, [1.0, 0.3], xs)
    basis = [lambda x: x ** -a, lambda x: x ** -a * math.log(x)]
    c = project(xs, ys, basis)
    worst = max(abs(c[0] * basis[0](x) + c[1] * basis[1](x) - y) for x, y in zip(xs, ys))
    return (-a, 1.0) if worst < 1e-8 else None
