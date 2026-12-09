"""ข้อ 17 — x²y″ + xy′ − 4y = 0: r² − 4 = 0, y = c₁x² + c₂x⁻². The answer is the sorted exponents (−2, 2).

``check`` reads them off RK4 samples in ln x (buu73248 ``_euler``).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"c": -4.0}
ANSWER = (-2.0, 2.0)
VARIANTS = [{"c": -1.0}, {"c": -9.0}, {"c": -2.25}]
TOL = 1e-6


def solve(c=-4.0):
    return (-math.sqrt(-c), math.sqrt(-c))


def check(c=-4.0):
    return tuple(sorted(z.real for z in exponents(1.0, c)))
