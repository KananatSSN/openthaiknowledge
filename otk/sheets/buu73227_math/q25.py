"""ข้อ 25 — x e^{xy} = c (c = 4): e^{xy} + x e^{xy}(y + x y′) = 0, so y′ = −(1 + xy)/x².

Evaluated on the curve (y = ln(c/x)/x) at x = 1, 2. ``check`` differences that explicit y.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"c": 4.0}
XS = (1.0, 2.0)
VARIANTS = [{"c": 1.0}, {"c": 10.0}, {"c": 0.5}]
TOL = 1e-6


def solve(c=4.0):
    return tuple(-(1 + x * (math.log(c / x) / x)) / (x * x) for x in XS)


def check(c=4.0):
    return tuple(deriv(lambda s: math.log(c / s) / s, x) for x in XS)


ANSWER = solve()
