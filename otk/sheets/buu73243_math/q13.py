"""ข้อ 13 — e^{1−kx} about x = 1/k (k = 3): e^{1−kx} = e^{−k(x − 1/k)} = Σ(−k)ⁿ(x − 1/k)ⁿ/n!:
1 − 3(x − 1/3) + (9/2)(x − 1/3)² − (9/2)(x − 1/3)³ + ….

The answer is the first four coefficients. ``check`` takes them by the Cauchy integral (buu73246 ``_conv.taylor``).
"""

import cmath
import math

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"k": 3.0}
ANSWER = (1.0, -3.0, 4.5, -4.5)
VARIANTS = [{"k": 1.0}, {"k": 2.0}, {"k": -1.0}]
TOL = 1e-9


def solve(k=3.0):
    return tuple((-k) ** n / math.factorial(n) for n in range(4))


def check(k=3.0):
    return taylor(lambda z: cmath.exp(1 - k * z), 1 / k, 4)
