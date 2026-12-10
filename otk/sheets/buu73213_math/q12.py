"""ข้อ 12 — ∫sin(x^{−2} + c)/x³ dx (c = 4): u = x^{−2} + c, du = −2x^{−3}dx, so (1/2)cos(x^{−2} + c) + C.

The answer is the coefficient 1/2 on cos(x^{−2} + c). ``check`` fits quadrature values on x ∈ [0.8, 2] (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 4.0}
ANSWER = 0.5
VARIANTS = [{"c": 0.0}, {"c": 1.0}, {"c": -2.0}]
TOL = 1e-7


def solve(c=4.0):
    return 0.5


def check(c=4.0):
    return fit(lambda x: math.sin(x ** -2 + c) / x ** 3, [lambda x: math.cos(x ** -2 + c)], 1.0, sample(0.8, 2.0, 10))[0]
