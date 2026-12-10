"""ข้อ 3 — ∫ x^{−n} ln x dx (n = 2016): by parts, x^{1−n} ln x/(1 − n) − x^{1−n}/(1 − n)² + C
= −(ln x)/(2015x^{2015}) − 1/(2015²x^{2015}) + C.

The answer is the coefficients on (x^{1−n} ln x, x^{1−n}): (−1/2015, −1/2015²). ``check`` fits quadrature values on
x ∈ [1, 1 + 3/n] (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 2016}
ANSWER = (-1 / 2015, -1 / 2015 ** 2)
VARIANTS = [{"n": 2}, {"n": 5}, {"n": 100}]
TOL = 1e-9


def solve(n=2016):
    return (1 / (1 - n), -1 / (1 - n) ** 2)


def check(n=2016):
    basis = [lambda x: x ** (1 - n) * math.log(x), lambda x: x ** (1 - n)]
    return fit(lambda x: x ** -n * math.log(x), basis, 1.0, sample(1.0 + 0.1 / n, 1.0 + 3.0 / n, 12))
