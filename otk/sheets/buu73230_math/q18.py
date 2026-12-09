"""ข้อ 18 — ∫sin(−ax)sin(bx)dx (a = 3, b = 5) = −½∫(cos((b − a)x) − cos((b + a)x))dx = sin(8x)/16 − sin(2x)/4 + C;
basis (sin((a + b)x), sin((b − a)x)).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [0.0, 1.0]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 3.0, "b": 5.0}
ANSWER = (1 / 16, -0.25)
VARIANTS = [{"a": 1.0}, {"b": 2.0}, {"a": 2.0, "b": 7.0}]
TOL = 1e-7


def solve(a=3.0, b=5.0):
    return (1 / (2 * (a + b)), -1 / (2 * (b - a)))


def check(a=3.0, b=5.0):
    basis = [lambda x: math.sin((a + b) * x), lambda x: math.sin((b - a) * x)]
    return fit(lambda x: math.sin(-a * x) * math.sin(b * x), basis, 0.0, sample(0.0, 1.0, 16))
