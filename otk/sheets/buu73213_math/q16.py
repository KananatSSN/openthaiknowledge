"""ข้อ 16 — ∫(a x² − 4x + 1)ln(3x)dx (a = 9): by parts with u = ln(3x),
(a x³/3 − 2x² + x)ln(3x) − a x³/9 + x² − x + C = (3x³ − 2x² + x)ln(3x) − x³ + x² − x + C.

The answer is the coefficients on (x³ln 3x, x²ln 3x, x ln 3x, x³, x², x). ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 9.0}
ANSWER = (3.0, -2.0, 1.0, -1.0, 1.0, -1.0)
VARIANTS = [{"a": 3.0}, {"a": 0.0}, {"a": -6.0}]
TOL = 1e-7


def solve(a=9.0):
    return (a / 3, -2.0, 1.0, -a / 9, 1.0, -1.0)


def check(a=9.0):
    def lg(x):
        return math.log(3 * x)

    basis = [lambda x: x ** 3 * lg(x), lambda x: x * x * lg(x), lambda x: x * lg(x), lambda x: x ** 3, lambda x: x * x, lambda x: x]
    return fit(lambda x: (a * x * x - 4 * x + 1) * lg(x), basis, 1.0, sample(0.4, 2.5, 18))
