"""ข้อ 7 — ∫ xⁿ ln x dx (n = 2) = x^{n+1} ln x/(n + 1) − x^{n+1}/(n + 1)² + C = (x³/3) ln x − x³/9 + C.

The answer is the coefficients on (x^{n+1} ln x, x^{n+1}): (1/3, −1/9). ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 2}
ANSWER = (1 / 3, -1 / 9)
VARIANTS = [{"n": 1}, {"n": 3}, {"n": 0}]
TOL = 1e-8


def solve(n=2):
    return (1 / (n + 1), -1 / (n + 1) ** 2)


def check(n=2):
    basis = [lambda x: x ** (n + 1) * math.log(x), lambda x: x ** (n + 1)]
    return fit(lambda x: x ** n * math.log(x), basis, 1.0, sample(0.5, 2.5, 10))
