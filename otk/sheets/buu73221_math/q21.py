"""ข้อ 21 — Maclaurin series of ln(x + 1) + c (c = 1): c + x − x²/2 + x³/3 − x⁴/4 + ⋯.

The answer is the coefficients of x⁰…x⁴: (1, 1, −1/2, 1/3, −1/4). ``check`` takes them by the Cauchy integral
(buu73246 ``_conv``).
"""

import cmath

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"c": 1.0}
ANSWER = (1.0, 1.0, -0.5, 1 / 3, -0.25)
VARIANTS = [{"c": 0.0}, {"c": -2.0}, {"c": 5.0}]
TOL = 1e-9


def solve(c=1.0):
    return (c,) + tuple((-1) ** (k + 1) / k for k in range(1, 5))


def check(c=1.0):
    return taylor(lambda z: cmath.log(z + 1) + c, 0.0, 5)
