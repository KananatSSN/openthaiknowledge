"""ข้อ 5.3 (digest 17) — √(x² + y² + 1) at (1.97, 2.06) from (2, 2): f = 3, f_x = f_y = 2/3, so f ≈ 3 + (2/3)(−0.03 + 0.06) = 3.02.

The answer is the estimate. ``check`` uses numeric partial derivatives at (2, 2).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"p": (1.97, 2.06)}
ANSWER = 3.02
VARIANTS = [{"p": (2.1, 2.0)}, {"p": (1.9, 1.95)}, {"p": (2.0, 2.0)}]
TOL = 1e-9


def solve(p=(1.97, 2.06)):
    return 3 + (2 / 3) * ((p[0] - 2) + (p[1] - 2))


def check(p=(1.97, 2.06)):
    def f(x, y):
        return math.sqrt(x * x + y * y + 1)

    fx = deriv(lambda x: f(x, 2.0), 2.0)
    fy = deriv(lambda y: f(2.0, y), 2.0)
    return f(2.0, 2.0) + fx * (p[0] - 2) + fy * (p[1] - 2)
