"""ข้อ 21 — cos(kx) about x = π/2 (k = 2): with t = x − π/2, cos(π + 2t) = −cos 2t = −1 + 2t² − (2/3)t⁴ + ⋯.

The answer is the coefficients of t⁰…t⁴: (−1, 0, 2, 0, −2/3). ``solve`` uses the cosine series of cos(kπ/2 + kt); ``check``
the Cauchy integral (buu73246 ``_conv``).
"""

import cmath
import math

from otk.sheets.buu73246_math._conv import taylor

PARAMS = {"k": 2.0}
ANSWER = (-1.0, 0.0, 2.0, 0.0, -2 / 3)
VARIANTS = [{"k": 1.0}, {"k": 3.0}, {"k": 4.0}]
TOL = 1e-9


def solve(k=2.0):
    """cos(kπ/2 + kt) = cos(kπ/2)cos kt − sin(kπ/2)sin kt."""
    c, s = math.cos(k * math.pi / 2), math.sin(k * math.pi / 2)
    out = []
    for n in range(5):
        if n % 2 == 0:
            out.append(c * (-1) ** (n // 2) * k ** n / math.factorial(n))
        else:
            out.append(-s * (-1) ** (n // 2) * k ** n / math.factorial(n))
    return tuple(round(v, 15) + 0.0 for v in out)


def check(k=2.0):
    return taylor(lambda z: cmath.cos(k * z), math.pi / 2, 5)
