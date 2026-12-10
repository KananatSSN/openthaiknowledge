"""ข้อ 11 — ∫cos(ax)cos(bx)dx (a = 4, b = 8) = sin((b − a)x)/(2(b − a)) + sin((a + b)x)/(2(a + b)) + C = sin 4x/8 + sin 12x/24 + C;
basis (sin((b − a)x), sin((a + b)x)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 1.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 4.0, "b": 8.0}
ANSWER = (0.125, 1 / 24)
VARIANTS = [{"a": 1.0}, {"b": 5.0}, {"a": 2.0, "b": 9.0}]
TOL = 1e-7


def solve(a=4.0, b=8.0):
    return (1 / (2 * (b - a)), 1 / (2 * (a + b)))


def check(a=4.0, b=8.0):
    basis = [lambda x: math.sin((b - a) * x), lambda x: math.sin((a + b) * x)]
    return fit(lambda x: math.cos(a * x) * math.cos(b * x), basis, 0.0, sample(0.0, 1.0, 16))
