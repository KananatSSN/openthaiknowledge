"""ข้อ 20 — y = sin(cos x) at x = x₀ (x₀ = π/2): y(x₀) = 0, y′ = −cos(cos x)sin x = −1: tangent y = −x + π/2, normal y = x − π/2.

The answer is ((tangent slope, intercept), (normal slope, intercept)). ``check`` differences y numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"x0": math.pi / 2}
ANSWER = ((-1.0, math.pi / 2), (1.0, -math.pi / 2))
VARIANTS = [{"x0": 1.0}, {"x0": 0.4}, {"x0": 2.5}]
TOL = 1e-7


def solve(x0=math.pi / 2):
    y0 = math.sin(math.cos(x0))
    m = -math.cos(math.cos(x0)) * math.sin(x0)
    return ((m, y0 - m * x0), (-1 / m, y0 + x0 / m))


def check(x0=math.pi / 2):
    def y(x):
        return math.sin(math.cos(x))

    m = deriv(y, x0)
    return ((m, y(x0) - m * x0), (-1 / m, y(x0) + x0 / m))
