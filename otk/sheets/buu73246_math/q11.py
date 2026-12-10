"""ข้อ 11 — (x − a)eˣ about x = a (a = 1): with t = x − a, t·e^{a}eᵗ = eᵃ Σ t^{n+1}/n!, so
e(x − 1) + e(x − 1)² + (e/2)(x − 1)³ + (e/6)(x − 1)⁴ + ⋯.

The answer is the coefficients of t¹…t⁴: (eᵃ, eᵃ, eᵃ/2, eᵃ/6). ``check`` takes them by the Cauchy integral (``_conv``).
"""

import cmath
import math

from ._conv import taylor

PARAMS = {"a": 1.0}
ANSWER = (math.e, math.e, math.e / 2, math.e / 6)
VARIANTS = [{"a": 0.0}, {"a": 2.0}, {"a": -1.0}]
TOL = 1e-9


def solve(a=1.0):
    return tuple(math.exp(a) / math.factorial(n) for n in range(4))


def check(a=1.0):
    return taylor(lambda z: (z - a) * cmath.exp(z), a, 5)[1:]
