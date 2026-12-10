"""ข้อ 4 — ∫((x − 1)(x + 1)/√x + 3(ln 2)⁷ + (cos x)/4 − x^{q})dx (q = √3/2)
= (2/5)x^{5/2} − 2√x + 3(ln 2)⁷x + (sin x)/4 − x^{q+1}/(q + 1) + C.

The answer is the coefficients on (x^{5/2}, √x, x, sin x, x^{q+1}). ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"q": math.sqrt(3) / 2}
ANSWER = (0.4, -2.0, 3 * math.log(2) ** 7, 0.25, -1 / (math.sqrt(3) / 2 + 1))
VARIANTS = [{"q": 2.0}, {"q": 0.5}, {"q": 3.5}]
TOL = 1e-7


def solve(q=math.sqrt(3) / 2):
    return (0.4, -2.0, 3 * math.log(2) ** 7, 0.25, -1 / (q + 1))


def check(q=math.sqrt(3) / 2):
    def integrand(x):
        return (x - 1) * (x + 1) / math.sqrt(x) + 3 * math.log(2) ** 7 + math.cos(x) / 4 - x ** q

    basis = [lambda x: x ** 2.5, math.sqrt, lambda x: x, math.sin, lambda x: x ** (q + 1)]
    return fit(integrand, basis, 0.5, sample(0.6, 2.0, 14))
