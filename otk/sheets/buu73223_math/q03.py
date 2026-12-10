"""ข้อ 3 — f″ = 4x, f′(0) = v₀ (1), f(1) = y₁ (−2): f = (2/3)x³ + v₀x + C with C = y₁ − 2/3 − v₀, so f = (2/3)x³ + x − 11/3.

The answer is the coefficients (x³, x², x, 1) = (2/3, 0, 1, −11/3). ``check`` integrates f″ twice by Gauss quadrature
from x = 0 (with f(0) unknown), fixes f(0) from f(1) = y₁ and fits a cubic with numpy.
"""

import numpy as np

from otk.sheets._shared.calculus import gauss, sample

PARAMS = {"v0": 1.0, "y1": -2.0}
ANSWER = (2 / 3, 0.0, 1.0, -11 / 3)
VARIANTS = [{"v0": 0.0}, {"y1": 1.0}, {"v0": -2.0, "y1": 3.0}]
TOL = 1e-8


def solve(v0=1.0, y1=-2.0):
    return (2 / 3, 0.0, v0, y1 - 2 / 3 - v0)


def check(v0=1.0, y1=-2.0):
    def slope(x):
        return v0 + gauss(lambda t: 4 * t, 0.0, x)

    def rise(x):
        return gauss(slope, 0.0, x)

    f0 = y1 - rise(1.0)
    xs = sample(-1.0, 2.0, 10)
    return tuple(float(c) for c in np.polyfit(xs, [f0 + rise(x) for x in xs], 3))
