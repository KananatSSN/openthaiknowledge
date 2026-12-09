"""ข้อ 10 — ∫3x²/(a² + x⁶)dx (a = 2): u = x³, ∫du/(a² + u²) = (1/a)arctan(x³/a) + C; basis (arctan(x³/a),).

The answer is the coefficients on the basis named above. ``check`` fits quadrature values on [-1.5, 1.5]
(buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"a": 2.0}
ANSWER = (0.5,)
VARIANTS = [{"a": 1.0}, {"a": 3.0}, {"a": 0.5}]
TOL = 1e-7


def solve(a=2.0):
    return (1 / a,)


def check(a=2.0):
    basis = [lambda x: math.atan(x ** 3 / a)]
    return fit(lambda x: 3 * x * x / (a * a + x ** 6), basis, 0.0, sample(-1.5, 1.5, 16))
