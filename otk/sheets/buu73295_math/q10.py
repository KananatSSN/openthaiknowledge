"""ข้อ 10 — ∫ ln x/x^n (n = 5) dx = x^{1−n}ln x/(1 − n) − x^{1−n}/(1 − n)² = −ln x/(4x⁴) − 1/(16x⁴) + C.

The answer is the coefficients on (x^{1−n}ln x, x^{1−n}). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"n": 5}
VARIANTS = [{"n": 2}, {"n": 3}, {"n": 0}]
TOL = 1e-7


def solve(n=5):
    return (1 / (1 - n), -1 / (1 - n) ** 2)


def check(n=5):
    return fit(lambda x: math.log(x) / x ** n, [lambda x: x ** (1 - n) * math.log(x), lambda x: x ** (1 - n)], 1.0, [1.0 + (3.0 - 1.0) * i / 10 for i in range(1, 11)])


ANSWER = solve()
