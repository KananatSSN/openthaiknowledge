"""ข้อ 4 — ∫ (n₂x² + n₁x + n₀)/((x² + w²)(x − 1)) dx ((5, −2, 12), w = 2): A = N(1)/(1 + w²) = 3, and
N − A(x² + w²) = (x − 1)(Bx + C) gives B = 2, C = 0, so 3 ln|x − 1| + ln(x² + 4) + C.

The answer is the coefficients on (ln|x − 1|, ln(x² + w²), arctan(x/w)): (A, B/2, C/w) = (3, 1, 0). ``check`` fits
quadrature values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"num": (5.0, -2.0, 12.0), "w": 2.0}
ANSWER = (3.0, 1.0, 0.0)
VARIANTS = [{"num": (0.0, 0.0, 5.0)}, {"w": 1.0}, {"num": (1.0, 3.0, -2.0), "w": 3.0}]
TOL = 1e-7


def solve(num=(5.0, -2.0, 12.0), w=2.0):
    n2, n1, n0 = num
    a = (n2 + n1 + n0) / (1 + w * w)
    b = n2 - a
    c = a * w * w - n0       # constant term of (x − 1)(Bx + C) is −C
    return (a, b / 2, c / w)


def check(num=(5.0, -2.0, 12.0), w=2.0):
    def integrand(x):
        return (num[0] * x * x + num[1] * x + num[2]) / ((x * x + w * w) * (x - 1))

    basis = [lambda x: math.log(abs(x - 1)), lambda x: math.log(x * x + w * w), lambda x: math.atan(x / w)]
    return fit(integrand, basis, 1.5, sample(1.6, 4.0, 14))
