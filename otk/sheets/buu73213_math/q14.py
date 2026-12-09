"""ข้อ 14 — ∫(a x + b)eˣ dx (a = 2, b = 1): by parts, (a x + b − a)eˣ + C = (2x − 1)eˣ + C.

The answer is the coefficients on (x eˣ, eˣ) = (a, b − a). ``check`` fits quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 2.0, "b": 1.0}
ANSWER = (2.0, -1.0)
VARIANTS = [{"a": 1.0}, {"b": 5.0}, {"a": -3.0, "b": 2.0}]
TOL = 1e-7


def solve(a=2.0, b=1.0):
    return (a, b - a)


def check(a=2.0, b=1.0):
    return fit(lambda x: (a * x + b) * math.exp(x), [lambda x: x * math.exp(x), math.exp], 0.0, sample(-1.0, 2.0, 12))
