"""ข้อ 14 — d/dx ∫_{x³}^{cos 2x}√(t² + t)dt = −2 sin 2x √(cos²2x + cos 2x) − 3x²√(x⁶ + x³) (FTC with the chain rule).

The answer is the derivative at x = 0.2, 0.4, 0.6. ``check`` differences the quadrature numerically (buu73217 ``_num``).
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 2.0}
XS = (0.2, 0.4, 0.6)
VARIANTS = [{"k": 1.0}, {"k": 1.5}, {"k": 0.5}]
TOL = 1e-6


def _g(t):
    return math.sqrt(t * t + t)


def solve(k=2.0):
    return tuple(-k * math.sin(k * x) * _g(math.cos(k * x)) - 3 * x * x * _g(x ** 3) for x in XS)


def check(k=2.0):
    return tuple(deriv(lambda u: gauss(_g, u ** 3, math.cos(k * u)), x) for x in XS)


ANSWER = solve()
