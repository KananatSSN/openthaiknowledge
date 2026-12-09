"""ข้อ 1 — 2x dx + y(1 + x²) dy = 0, y(0) = y₀ (y₀ = −2): y²/2 = −ln(1 + x²) + y₀²/2, so y = −√(4 − 2 ln(1 + x²)).

The answer is (A, B) in y² = A ln(1 + x²) + B: (−2, 4). ``check`` integrates with RK4 and fits y² on {ln(1 + x²), 1}.
"""

import math

from otk.sheets._shared.calculus import project, sample, trajectory

PARAMS = {"y0": -2.0}
ANSWER = (-2.0, 4.0)
VARIANTS = [{"y0": 3.0}, {"y0": -1.5}, {"y0": 2.0}]
TOL = 1e-7


def solve(y0=-2.0):
    return (-2.0, y0 * y0)


def check(y0=-2.0):
    xs = sample(0.0, 0.8)
    ys = trajectory(lambda x, s: [-2 * x / (s[0] * (1 + x * x))], 0.0, [y0], xs)
    return project(xs, [y * y for y in ys], [lambda x: math.log(1 + x * x), lambda x: 1.0])
