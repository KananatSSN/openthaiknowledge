"""ข้อ 12 — x²y″ − 3xy′ + 4y = 0 with y₁ = x²: r(r − 1) − 3r + 4 = (r − 2)², a double root, so reduction of order gives
y₂ = x² ln x and y = c₁x² + c₂x² ln x. The answer is (double root, 1 for the ln x factor) = (2, 1).

``check`` integrates from x = 1 with RK4, fits {x², x² ln x}, and checks the fit is exact by its residual.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"m": 2.0}
ANSWER = (2.0, 1.0)
VARIANTS = [{"m": 1.0}, {"m": 3.0}, {"m": -1.0}]
TOL = 1e-9


def solve(m=2.0):
    """x²y″ + (1 − 2m)xy′ + m²y = 0 has the double root m (m = 2 is the sheet's equation)."""
    return (m, 1.0)


def check(m=2.0):
    xs = sample(1.0, 3.0)
    ys = trajectory(lambda x, s: [s[1], (-(1 - 2 * m) * x * s[1] - m * m * s[0]) / (x * x)], 1.0, [1.0, 0.3], xs)
    basis = [lambda x: x ** m, lambda x: x ** m * math.log(x)]
    c = project(xs, ys, basis)
    worst = max(abs(c[0] * basis[0](x) + c[1] * basis[1](x) - y) for x, y in zip(xs, ys))
    return (m, 1.0) if worst < 1e-8 else None
