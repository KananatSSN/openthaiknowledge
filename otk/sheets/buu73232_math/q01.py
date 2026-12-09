"""ข้อ 1 — ∫(bˣ − eˣ/3 − 3sin x + x^e)dx (b = 2) = bˣ/ln b − eˣ/3 + 3cos x + x^{e+1}/(e + 1) + C; basis (bˣ, eˣ, cos x, x^{e+1}).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.5, 2.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"b": 2.0}
ANSWER = (1 / math.log(2), -1 / 3, 3.0, 1 / (math.e + 1))
VARIANTS = [{"b": 3.0}, {"b": 10.0}, {"b": 0.5}]
TOL = 1e-7


def solve(b=2.0):
    return (1 / math.log(b), -1 / 3, 3.0, 1 / (math.e + 1))


def check(b=2.0):
    basis = [lambda x: b ** x, math.exp, math.cos, lambda x: x ** (math.e + 1)]
    return fit(lambda x: b ** x - math.exp(x) / 3 - 3 * math.sin(x) + x ** math.e, basis, 1.0, sample(0.5, 2.5, 16))
