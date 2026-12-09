"""ข้อ 10 — ∫(2/(x² + 9) − 3/(2x) + bˣ + 5csc²x − 2017)dx (b = π) = (2/3)arctan(x/3) − (3/2)ln|x| + bˣ/ln b − 5cot x − 2017x + C;
basis (arctan(x/3), ln x, bˣ, cot x, x).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 2.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": math.pi}
ANSWER = (2 / 3, -1.5, 1 / math.log(math.pi), -5.0, -2017.0)
VARIANTS = [{"b": 2.0}, {"b": math.e}, {"b": 0.5}]
TOL = 1e-7


def solve(b=math.pi):
    return (2 / 3, -1.5, 1 / math.log(b), -5.0, -2017.0)


def check(b=math.pi):
    basis = [lambda x: math.atan(x / 3), math.log, lambda x: b ** x, lambda x: 1 / math.tan(x), lambda x: x]
    return fit(lambda x: 2 / (x * x + 9) - 3 / (2 * x) + b ** x + 5 / math.sin(x) ** 2 - 2017, basis, 1.0, sample(0.5, 2.5, 16))
