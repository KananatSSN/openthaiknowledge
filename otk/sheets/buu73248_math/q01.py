"""ข้อ 1 — y dy + e^{−ax}(1 + y²) dx = 0, y(0) = y₀ (a = 2, y₀ = 1): separable, ln(1 + y²) = (2/a)e^{−ax} + C, so
1 + y² = (1 + y₀²) e^{(2/a)(e^{−ax} − 1)} = 2e^{e^{−2x} − 1}.

The answer is (A, B) in ln(1 + y²) = A e^{−ax} + B: (1, ln 2 − 1). ``check`` integrates with RK4 and fits ln(1 + y²)
on {e^{−ax}, 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"a": 2.0, "y0": 1.0}
ANSWER = (1.0, math.log(2) - 1)
VARIANTS = [{"a": 1.0}, {"y0": 2.0}, {"a": 4.0, "y0": 2.0}]
TOL = 1e-7


def solve(a=2.0, y0=1.0):
    return (2 / a, math.log(1 + y0 * y0) - 2 / a)


def check(a=2.0, y0=1.0):
    xs = sample(0.0, 0.3)
    ys = trajectory(lambda x, s: [-math.exp(-a * x) * (1 + s[0] ** 2) / s[0]], 0.0, [y0], xs)
    return project(xs, [math.log(1 + y * y) for y in ys], [lambda x: math.exp(-a * x), lambda x: 1.0])
