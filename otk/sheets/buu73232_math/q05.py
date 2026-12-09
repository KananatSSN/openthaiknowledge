"""ข้อ 5 — ∫sec²(√(ln x))/(x√(ln x))dx: u = √(ln x), du = dx/(2x√(ln x)), so 2tan(√(ln x)) + C. The parameter k scales the integrand;
basis (tan √(ln x),).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [1.5, 4.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
ANSWER = (2.0,)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-7


def solve(k=1.0):
    return (2 * k,)


def check(k=1.0):
    basis = [lambda x: math.tan(math.sqrt(math.log(x)))]
    return fit(lambda x: k / (math.cos(math.sqrt(math.log(x))) ** 2 * x * math.sqrt(math.log(x))), basis, 2.0, sample(1.5, 4.0, 16))
