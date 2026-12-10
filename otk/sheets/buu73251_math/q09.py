"""ข้อ 9 — ผลเฉลยทั่วไปของ y″ + (3/x)y′ − (3/x²)y = 0: y = c₁x + c₂x⁻³; the exponents solve r(r − 1) + 3r − 3 = 0.

The answer is the sorted exponents (−3, 1). ``check`` reads them off RK4 samples in ln x (buu73248 ``_euler``, on the
equation multiplied by x²).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"p": 3.0, "q": -3.0}
ANSWER = (-3.0, 1.0)
VARIANTS = [{"q": -8.0}, {"p": 1.0, "q": -4.0}, {"p": 4.0, "q": 2.0}]
TOL = 1e-6


def solve(p=3.0, q=-3.0):
    d = math.sqrt((p - 1) ** 2 - 4 * q)
    return ((1 - p - d) / 2, (1 - p + d) / 2)


def check(p=3.0, q=-3.0):
    return tuple(sorted(z.real for z in exponents(p, q)))
