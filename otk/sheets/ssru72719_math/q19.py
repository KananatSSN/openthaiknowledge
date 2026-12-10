"""ข้อ 2.8 (digest 19) — ∫ (x³ + 5x² − 4x)/((x² − 4)(x² + 1)) dx = ln|x − 2| − ln|x + 2| + (1/2)ln(x² + 1) + arctan x + C.

The answer is the coefficients on (ln|x − 2|, ln|x + 2|, ln(x² + 1), arctan x). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 5.0}
VARIANTS = [{"k": 0.0}, {"k": 1.0}, {"k": -3.0}]
TOL = 1e-6


def solve(k=5.0):
    # N = x³ + kx² − 4x = A(x + 2)(x² + 1) + B(x − 2)(x² + 1) + (Cx + D)(x² − 4); A = N(2)/20, B = N(−2)/(−20)
    A = (8 + 4 * k - 8) / 20
    B = (-8 + 4 * k + 8) / (-20)
    C = 1 - A - B                                    # x³ coefficient
    D = (k - 2 * A + 2 * B) / 1                     # x² coefficient: 2A − 2B + D = k
    return (A, B, C / 2, D)


def check(k=5.0):
    return fit(lambda x: (x ** 3 + k * x * x - 4 * x) / ((x * x - 4) * (x * x + 1)), [lambda x: math.log(abs(x - 2)), lambda x: math.log(abs(x + 2)), lambda x: math.log(x * x + 1), math.atan], 3.0, [3.0 + (8.0 - 3.0) * i / 12 for i in range(1, 13)])


ANSWER = solve()
