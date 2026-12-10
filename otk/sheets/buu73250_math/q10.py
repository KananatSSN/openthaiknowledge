"""ข้อ 10 — x²y″ − 6xy′ + 12y = 0 with y₁ = x³: r(r − 1) − 6r + 12 = (r − 3)(r − 4), so y = c₁x³ + c₂x⁴.

The answer is the sorted exponents (3, 4). ``check`` integrates with RK4 and reads the exponents off samples in ln x
(buu73248 ``_euler``).
"""

import math

from otk.sheets.buu73248_math._euler import exponents

PARAMS = {"b": -6.0, "c": 12.0}
ANSWER = (3.0, 4.0)
VARIANTS = [{"b": -4.0, "c": 6.0}, {"b": -2.0, "c": 2.0}, {"b": -8.0, "c": 20.0}]
TOL = 1e-6


def solve(b=-6.0, c=12.0):
    # r² + (b − 1)r + c = 0
    d = math.sqrt((b - 1) ** 2 - 4 * c)
    return ((1 - b - d) / 2, (1 - b + d) / 2)


def check(b=-6.0, c=12.0):
    return tuple(sorted(z.real for z in exponents(b, c)))
