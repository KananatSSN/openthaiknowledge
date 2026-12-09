"""ข้อ 1 — h(x) = ∫_{−√3}^{kx+c} 3^{t²+1} sin²t dt (k = 5, c = 2): h′(x) = k·3^{(kx+c)²+1} sin²(kx + c).

The answer is h′ at x = −0.3, −0.2. ``check`` differentiates the quadrature numerically (buu73217 ``_num``).
"""

import math

from otk.sheets._shared.calculus import gauss
from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 5.0, "c": 2.0}
XS = (-0.3, -0.2)
VARIANTS = [{"k": 1.0}, {"c": 0.0}, {"k": 2.0, "c": 1.0}]
TOL = 1e-6


def _g(t):
    return 3 ** (t * t + 1) * math.sin(t) ** 2


def solve(k=5.0, c=2.0):
    return tuple(k * _g(k * x + c) for x in XS)


def check(k=5.0, c=2.0):
    return tuple(deriv(lambda x: gauss(_g, -math.sqrt(3), k * x + c), x) for x in XS)


ANSWER = solve()
