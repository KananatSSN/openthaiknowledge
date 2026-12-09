"""ข้อ 7 — ∫ k(2x² − 1)/(2x³ − 3x + 7) dx (k = 1): the numerator is k/3 times the denominator's derivative, so
(k/3) ln|2x³ − 3x + 7| + C. The answer is k/3. ``check`` fits quadrature values on ln|u| (``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"k": 1.0}
ANSWER = 1 / 3
VARIANTS = [{"k": 3.0}, {"k": -2.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=1.0):
    return k / 3


def check(k=1.0):
    def u(x):
        return 2 * x ** 3 - 3 * x + 7

    return fit(lambda x: k * (2 * x * x - 1) / u(x), [lambda x: math.log(abs(u(x)))], 0.0, sample(0.2, 1.5, 10))[0]
