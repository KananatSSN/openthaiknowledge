"""ข้อ 5.2 (digest 16) — z = f(x, y), x = s√t, y = s² + t²: at (s, t) = (1, 1), (x, y) = (1, 2), x_t = s/(2√t) = 1/2, y_t = 2t = 2, so
z_t = f_x·x_t + f_y·y_t = 2·(1/2) + 1·2 = 3.

The answer is z_t. ``check`` takes a concrete f with the given partial derivatives at (1, 2) (plus curvature terms) and differences
z(s, t) in t numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"fx": 2.0, "fy": 1.0}
ANSWER = 3.0
VARIANTS = [{"fx": 0.0}, {"fy": -3.0}, {"fx": 1.5, "fy": 4.0}]
TOL = 1e-8


def solve(fx=2.0, fy=1.0):
    return fx * 0.5 + fy * 2.0


def check(fx=2.0, fy=1.0):
    def f(x, y):
        return 7 + fx * (x - 1) + fy * (y - 2) + 0.4 * (x - 1) ** 2 - 0.3 * (x - 1) * (y - 2)

    return deriv(lambda t: f(1.0 * math.sqrt(t), 1.0 + t * t), 1.0)
