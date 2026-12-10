"""ข้อ 2.7 (digest 18) — ∫ √(1 + ⁴√x) dx = 8u^{9/2}/9 − 24u^{7/2}/7 + 24u^{5/2}/5 − 8u^{3/2}/3 with u = 1 + x^{1/4} (x = (u − 1)⁴, dx = 4(u − 1)³du) + C.

The answer is the coefficients on (u^{9/2}, u^{7/2}, u^{5/2}, u^{3/2}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"s": 1.0}
VARIANTS = [{"s": 2.0}, {"s": 0.5}, {"s": 3.0}]
TOL = 1e-6


def solve(s=1.0):
    return tuple(s ** 0.5 * c for c in (8 / 9, -24 / 7, 24 / 5, -8 / 3))


def check(s=1.0):
    return fit(lambda x: math.sqrt(s * (1 + x ** 0.25)), [lambda x: (1 + x ** 0.25) ** 4.5, lambda x: (1 + x ** 0.25) ** 3.5, lambda x: (1 + x ** 0.25) ** 2.5, lambda x: (1 + x ** 0.25) ** 1.5], 0.5, [0.5 + (20.0 - 0.5) * i / 12 for i in range(1, 13)])


ANSWER = solve()
