"""ข้อ 13 — ∫bˣ/(bˣ + c)dx (b = 2, c = 5): u = bˣ + c, du = bˣ ln b dx, so ln(bˣ + c)/ln b + C.

The answer is the coefficient 1/ln b on ln(bˣ + c). ``check`` fits quadrature values on x ∈ [−2, 3] (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 2.0, "c": 5.0}
ANSWER = 1 / math.log(2)
VARIANTS = [{"b": 3.0}, {"c": 1.0}, {"b": 10.0, "c": 0.5}]
TOL = 1e-7


def solve(b=2.0, c=5.0):
    return 1 / math.log(b)


def check(b=2.0, c=5.0):
    return fit(lambda x: b ** x / (b ** x + c), [lambda x: math.log(b ** x + c)], 0.0, sample(-2.0, 3.0, 10))[0]
