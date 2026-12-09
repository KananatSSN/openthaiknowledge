"""ข้อ 1 — ∫(x⁴√x + sinh x/2 + 3csc²x − bˣ)dx (b = 10) = (2/11)x^{11/2} + cosh x/2 − 3cot x − bˣ/ln b + C; basis (x^{11/2}, cosh x, cot x, bˣ).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.5, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 10.0}
ANSWER = (2 / 11, 0.5, -3.0, -1 / math.log(10))
VARIANTS = [{"b": 2.0}, {"b": 3.0}, {"b": 0.5}]
TOL = 1e-7


def solve(b=10.0):
    return (2 / 11, 0.5, -3.0, -1 / math.log(b))


def check(b=10.0):
    basis = [lambda x: x ** 5.5, math.cosh, lambda x: 1 / math.tan(x), lambda x: b ** x]
    return fit(lambda x: x ** 4.5 + math.sinh(x) / 2 + 3 / math.sin(x) ** 2 - b ** x, basis, 1.0, sample(0.5, 2.0, 16))
