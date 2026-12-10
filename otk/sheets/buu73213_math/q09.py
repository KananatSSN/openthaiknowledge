"""ข้อ 9 — ∫((√x − x³)/x⁴ − csc x cot x + bˣ + 1/e)dx (b = 4) = −(2/5)x^{−5/2} − ln|x| + csc x + bˣ/ln b + x/e + C.

The answer is the coefficients on (x^{−5/2}, ln x, csc x, bˣ, x). ``check`` fits quadrature values on x ∈ [0.5, 2.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 4.0}
ANSWER = (-0.4, -1.0, 1.0, 1 / math.log(4), 1 / math.e)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-7


def solve(b=4.0):
    return (-0.4, -1.0, 1.0, 1 / math.log(b), 1 / math.e)


def check(b=4.0):
    def integrand(x):
        return (math.sqrt(x) - x ** 3) / x ** 4 - 1 / (math.sin(x) * math.tan(x)) + b ** x + 1 / math.e

    basis = [lambda x: x ** -2.5, math.log, lambda x: 1 / math.sin(x), lambda x: b ** x, lambda x: x]
    return fit(integrand, basis, 1.0, sample(0.5, 2.5, 16))
