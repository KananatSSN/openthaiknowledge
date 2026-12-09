"""ข้อ 4 (digest 15) — F(x) = ∫_{1/x}^{1/(2x)} (sin t)/t dt: F′(x) = (sin(1/(2x))/(1/(2x)))·(−1/(2x²)) − (sin(1/x)/(1/x))·(−1/x²)
= (sin(1/x) − sin(1/(2x)))/x; at a = 1/π: π(0 − 1) = −π.

The answer is F′(a). ``check`` differences the Gauss-quadrature integral numerically.
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"a": 1 / math.pi}
ANSWER = -math.pi
VARIANTS = [{"a": 1.0}, {"a": 0.5}, {"a": 2 / math.pi}]
TOL = 1e-7


def solve(a=1 / math.pi):
    return (math.sin(1 / a) - math.sin(1 / (2 * a))) / a


def check(a=1 / math.pi):
    return deriv(lambda x: gauss(lambda t: math.sin(t) / t, 1 / x, 1 / (2 * x)), a)
