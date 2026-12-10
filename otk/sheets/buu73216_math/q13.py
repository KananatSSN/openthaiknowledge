"""ข้อ 13 — y = −1/√(kx) + (ln 2)eˣ/11 + ⁴√(x³) (k = 3): y′ = 1/(2√k x^{3/2}) + (ln 2)eˣ/11 + 3/(4x^{1/4})
(for k = 3, 1/(2√3 x^{3/2}) = √3/(6x^{3/2})).

The answer is y′ at x = 0.5, 1.0, 2.0. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 3.0}
XS = (0.5, 1.0, 2.0)
VARIANTS = [{"k": 1.0}, {"k": 4.0}, {"k": 0.5}]
TOL = 1e-6


def _y(k=3.0):
    return lambda x: -1 / math.sqrt(k * x) + math.log(2) * math.exp(x) / 11 + x ** 0.75


def solve(k=3.0):
    return tuple(1 / (2 * math.sqrt(k) * x ** 1.5) + math.log(2) * math.exp(x) / 11 + 3 / (4 * x ** 0.25) for x in XS)


def check(k=3.0):
    return tuple(deriv(_y(k), x) for x in XS)


ANSWER = solve()
