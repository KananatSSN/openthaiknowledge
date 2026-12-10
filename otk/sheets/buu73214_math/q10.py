"""ข้อ 10 — ∫ (1 − m x²) ln x dx (m = 3): by parts with u = ln x, v = x − m x³/3:
(x − (m/3)x³) ln x − x + (m/9)x³ + C = (x − x³) ln x + x³/3 − x + C.

The answer is the coefficients on (x ln x, x³ ln x, x³, x): (1, −m/3, m/9, −1). ``check`` fits quadrature values (``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample

from ._anti import fit

PARAMS = {"m": 3.0}
ANSWER = (1.0, -1.0, 1 / 3, -1.0)
VARIANTS = [{"m": 6.0}, {"m": -3.0}, {"m": 1.0}]
TOL = 1e-8


def solve(m=3.0):
    return (1.0, -m / 3, m / 9, -1.0)


def check(m=3.0):
    basis = [lambda x: x * math.log(x), lambda x: x ** 3 * math.log(x), lambda x: x ** 3, lambda x: x]
    return fit(lambda x: (1 - m * x * x) * math.log(x), basis, 1.0, sample(0.5, 2.5, 14))
