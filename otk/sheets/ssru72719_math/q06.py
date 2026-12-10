"""ข้อ 1.6 — F(x) = d/dx ∫₋₁ˣ e^{−t²}dt = e^{−x²} (fundamental theorem): F(a) at a = 0 is 1.

The answer is F(a). ``check`` differences the Gauss-quadrature integral numerically.
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 0.0}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"a": -0.5}, {"a": 2.0}]
TOL = 1e-8


def solve(a=0.0):
    return math.exp(-a * a)


def check(a=0.0):
    return deriv(lambda x: gauss(lambda t: math.exp(-t * t), -1.0, x), a)
