"""ข้อ 27 — x² + y² = r² (r = 3) at (x₀, −√(r² − x₀²)) = (1, −√8): slope −x/y = 1/√8 = √2/4; tangent y + 2√2 = (√2/4)(x − 1);
the normal has slope −2√2 and passes through the centre: y = −2√2x.

The answer is ((tangent slope, intercept), (normal slope, intercept)). ``check`` differences the lower semicircle.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"r": 3.0, "x0": 1.0}
ANSWER = ((math.sqrt(2) / 4, -2 * math.sqrt(2) - math.sqrt(2) / 4), (-2 * math.sqrt(2), 0.0))
VARIANTS = [{"r": 5.0}, {"x0": 2.0}, {"r": 2.0, "x0": -1.0}]
TOL = 1e-7


def solve(r=3.0, x0=1.0):
    y0 = -math.sqrt(r * r - x0 * x0)
    m = -x0 / y0
    return ((m, y0 - m * x0), (-1 / m, y0 + x0 / m))


def check(r=3.0, x0=1.0):
    def lower(x):
        return -math.sqrt(r * r - x * x)

    m = deriv(lower, x0)
    y0 = lower(x0)
    return ((m, y0 - m * x0), (-1 / m, y0 + x0 / m))
