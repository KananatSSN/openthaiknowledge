"""ข้อ 2.6 (digest 17) — ∫ x^k ln x (k = 1) dx = x^{k+1}ln x/(k + 1) − x^{k+1}/(k + 1)² = (x²/2)ln x − x²/4 + C.

The answer is the coefficients on (x^{k+1}ln x, x^{k+1}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"k": 1.0}
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
TOL = 1e-7


def solve(k=1.0):
    return (1 / (k + 1), -1 / (k + 1) ** 2)


def check(k=1.0):
    return fit(lambda x: x ** k * math.log(x), [lambda x: x ** (k + 1) * math.log(x), lambda x: x ** (k + 1)], 1.0, [1.0 + (3.0 - 1.0) * i / 12 for i in range(1, 13)])


ANSWER = solve()
