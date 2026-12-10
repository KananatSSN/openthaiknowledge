"""ข้อ 5 — ∫x^p ln x dx (p = 5/2) = x^{p+1}ln x/(p + 1) − x^{p+1}/(p + 1)² + C = (2/7)x^{7/2}ln x − (4/49)x^{7/2} + C;
basis (x^{p+1} ln x, x^{p+1}).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on x ∈ [0.5, 2.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"p": 2.5}
ANSWER = (2 / 7, -4 / 49)
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 4.0}]
TOL = 1e-7


def solve(p=2.5):
    return (1 / (p + 1), -1 / (p + 1) ** 2)


def check(p=2.5):
    basis = [lambda x: x ** (p + 1) * math.log(x), lambda x: x ** (p + 1)]
    return fit(lambda x: x ** p * math.log(x), basis, 1.0, sample(0.5, 2.0, 16))
