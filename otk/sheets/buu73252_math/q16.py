"""ข้อ 16 — x²y″ + 5xy′ − 5y = 0 with y₁ = x: r² + 4r − 5 = (r + 5)(r − 1), so y = c₁x + c₂x⁻⁵.

The answer is the sorted exponents (−5, 1). ``check`` reads them off RK4 samples in ln x (buu73248 ``_euler``).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"b": 5.0, "c": -5.0}
ANSWER = (-5.0, 1.0)
VARIANTS = [{"c": -12.0}, {"b": 3.0, "c": -3.0}, {"b": 2.0, "c": -6.0}]
TOL = 1e-6


def solve(b=5.0, c=-5.0):
    d = math.sqrt((b - 1) ** 2 - 4 * c)
    return ((1 - b - d) / 2, (1 - b + d) / 2)


def check(b=5.0, c=-5.0):
    return tuple(sorted(z.real for z in exponents(b, c)))
