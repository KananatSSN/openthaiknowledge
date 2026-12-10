"""ข้อ 5 — x²y″ + 5xy′ + 3y = 0 กำหนด x = eᵗ: y_tt + 4y_t + 3y = 0, roots −1, −3, so y = c₁/x + c₂/x³.

The answer is the sorted exponents (−3, −1). ``check`` integrates with RK4 and reads the exponents off samples in ln x
(buu73248 ``_euler``).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"b": 5.0, "c": 3.0}
ANSWER = (-3.0, -1.0)
VARIANTS = [{"b": 4.0, "c": 2.0}, {"b": 2.0, "c": -2.0}, {"b": 6.0, "c": 6.0}]
TOL = 1e-6


def solve(b=5.0, c=3.0):
    d = math.sqrt((b - 1) ** 2 - 4 * c)
    return ((1 - b - d) / 2, (1 - b + d) / 2)


def check(b=5.0, c=3.0):
    return tuple(sorted(z.real for z in exponents(b, c)))
