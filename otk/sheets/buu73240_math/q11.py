"""ข้อ 11 — sin x about a = π/3: sin a + cos a (x − a) − (sin a/2)(x − a)² − (cos a/6)(x − a)³ + … =
√3/2 + (1/2)(x − π/3) − (√3/4)(x − π/3)² − (1/12)(x − π/3)³ + ….

The answer is the first four coefficients. ``check`` takes them by the Cauchy integral (buu73246 ``_conv.taylor``).
"""

import cmath
import math

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"a": math.pi / 3}
ANSWER = (math.sqrt(3) / 2, 0.5, -math.sqrt(3) / 4, -1 / 12)
VARIANTS = [{"a": 0.0}, {"a": math.pi / 4}, {"a": 1.0}]
TOL = 1e-9


def solve(a=math.pi / 3):
    return (math.sin(a), math.cos(a), -math.sin(a) / 2, -math.cos(a) / 6)


def check(a=math.pi / 3):
    return taylor(cmath.sin, a, 4)
