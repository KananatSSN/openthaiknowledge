"""ข้อ 10 — y″ + 3y′ + 2y = e^{mx} (m = 1) by variation of parameters: y_p = e^{mx}/(m² + 3m + 2) = eˣ/6.

With y₁ = e^{−x}, y₂ = e^{−2x}, W = −e^{−3x}: y_p = −y₁∫y₂r/W + y₂∫y₁r/W = e^{mx}(1/(m + 1) − 1/(m + 2)). The answer is the
coefficient 1/6. ``check`` integrates from zero data with RK4 and fits {e^{mx}, e^{−x}, e^{−2x}}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"m": 1.0}
ANSWER = 1 / 6
VARIANTS = [{"m": 0.0}, {"m": 2.0}, {"m": -3.0}]
TOL = 1e-6


def solve(m=1.0):
    return 1 / (m + 1) - 1 / (m + 2)


def check(m=1.0):
    xs = sample(0.0, 1.5, 12)
    ys = trajectory(lambda x, s: [s[1], math.exp(m * x) - 3 * s[1] - 2 * s[0]], 0.0, [0.0, 0.0], xs)
    return project(xs, ys, [lambda x: math.exp(m * x), lambda x: math.exp(-x), lambda x: math.exp(-2 * x)])[0]
