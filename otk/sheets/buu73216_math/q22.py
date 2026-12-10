"""ข้อ 22 — ∫(a/x⁵ − ∛(x²) − (x² − x)/x² − 2sec²x)dx (a = 4) = −(a/4)x^{−4} − (3/5)x^{5/3} − x + ln|x| − 2tan x + C.

The answer is the coefficients on (x^{−4}, x^{5/3}, x, ln x, tan x). ``check`` fits quadrature values on x ∈ [0.4, 1.3]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 4.0}
ANSWER = (-1.0, -0.6, -1.0, 1.0, -2.0)
VARIANTS = [{"a": 1.0}, {"a": -8.0}, {"a": 0.0}]
TOL = 1e-7


def solve(a=4.0):
    return (-a / 4, -0.6, -1.0, 1.0, -2.0)


def check(a=4.0):
    def integrand(x):
        return a / x ** 5 - x ** (2 / 3) - (x * x - x) / (x * x) - 2 / math.cos(x) ** 2

    basis = [lambda x: x ** -4, lambda x: x ** (5 / 3), lambda x: x, math.log, math.tan]
    return fit(integrand, basis, 1.0, sample(0.4, 1.3, 16))
