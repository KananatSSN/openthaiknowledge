"""ข้อ 20 — y = √(1 + x³) at (2, 3) with dy/dt = r (r = 4): dy/dt = (3x²/(2y)) dx/dt, so dx/dt = r·2y/(3x²) = 2 cm/s.

The answer is 2. ``check`` differences y(x) numerically at x = 2 and divides.
"""

import math

from ._num import deriv

PARAMS = {"r": 4.0, "x0": 2.0}
ANSWER = 2.0
VARIANTS = [{"r": 1.0}, {"x0": 1.0}, {"x0": 3.0, "r": -2.0}]
TOL = 1e-8


def solve(r=4.0, x0=2.0):
    y0 = math.sqrt(1 + x0 ** 3)
    return r * 2 * y0 / (3 * x0 * x0)


def check(r=4.0, x0=2.0):
    return r / deriv(lambda x: math.sqrt(1 + x ** 3), x0)
