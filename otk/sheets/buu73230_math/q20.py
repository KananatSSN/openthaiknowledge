"""ข้อ 20 — ∫csc⁴(kx)/cot(kx)dx (k = 3): c = cot kx, dc = −k csc²kx dx: −(1/k)∫(1 + c²)/c dc = −(1/k)ln|cot kx| − cot²(kx)/(2k) + C;
basis (ln cot kx, cot² kx).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.06666666666666667, 0.43333333333333335]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 3.0}
ANSWER = (-1 / 3, -1 / 6)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=3.0):
    return (-1 / k, -1 / (2 * k))


def check(k=3.0):
    basis = [lambda x: math.log(1 / math.tan(k * x)), lambda x: 1 / math.tan(k * x) ** 2]
    return fit(lambda x: math.tan(k * x) / math.sin(k * x) ** 4, basis, 0.09999999999999999, sample(0.2 / k, 1.3 / k, 16))
