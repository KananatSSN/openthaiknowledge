"""ข้อ 8 — ∫ (n₂x² + n₁x + n₀)/((x − 1)(x² + 1)) dx ((1, 1, 2)): A = N(1)/2 = 2, and N − A(x² + 1) = (x − 1)(Bx + C) gives
B = −1, C = 0, so 2 ln|x − 1| − (1/2) ln(x² + 1) + C.

The answer is the coefficients on (ln|x − 1|, ln(x² + 1), arctan x): (A, B/2, C) = (2, −1/2, 0). ``check`` fits quadrature
values (buu73214 ``_anti``).
"""

import math

from otk.sheets._shared.calculus import sample
from otk.sheets.buu73214_math._anti import fit

PARAMS = {"num": (1.0, 1.0, 2.0)}
ANSWER = (2.0, -0.5, 0.0)
VARIANTS = [{"num": (0.0, 0.0, 1.0)}, {"num": (3.0, 0.0, 1.0)}, {"num": (1.0, -2.0, 5.0)}]
TOL = 1e-7


def solve(num=(1.0, 1.0, 2.0)):
    n2, n1, n0 = num
    a = (n2 + n1 + n0) / 2
    b = n2 - a           # x² coefficient of (x − 1)(Bx + C)
    c = a - n0           # constant term: −C = n0 − A
    return (a, b / 2, c)


def check(num=(1.0, 1.0, 2.0)):
    def integrand(x):
        return (num[0] * x * x + num[1] * x + num[2]) / ((x - 1) * (x * x + 1))

    basis = [lambda x: math.log(abs(x - 1)), lambda x: math.log(x * x + 1), math.atan]
    return fit(integrand, basis, 1.5, sample(1.6, 4.0, 14))
