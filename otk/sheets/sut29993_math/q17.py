"""ข้อ 17 — เส้นสัมผัสของ cos x/(1 − sin x) ที่ x₀ = 0: slope 1, through (0, 1): y = x + 1.

The answer is (slope, intercept) = (1, 1). ``check`` fits a line to the graph very close to x₀.
"""

import math

from otk.sheets._shared.calculus import project

PARAMS = {"x0": 0.0}
ANSWER = (1.0, 1.0)
VARIANTS = [{"x0": 0.5}, {"x0": -1.0}, {"x0": 1.0}]
TOL = 1e-6


def _f(x):
    return math.cos(x) / (1 - math.sin(x))


def solve(x0=0.0):
    m = 1 / (1 - math.sin(x0))
    return (m, _f(x0) - m * x0)


def check(x0=0.0):
    xs = [x0 + 1e-6 * k for k in (-2, -1, 1, 2)]
    m, _ = project(xs, [_f(x) for x in xs], [lambda x: 1.0, lambda x: x - x0])[::-1]
    return (m, _f(x0) - m * x0)
