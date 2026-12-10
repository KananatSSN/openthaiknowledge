"""ข้อ 7 — ∫ tan(c + ln x)/x (c = 4) dx = −ln|cos(c + ln x)| + C.

The answer is the coefficients on (ln|cos(c + ln x)|). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"c": 4.0}
VARIANTS = [{"c": 0.0}, {"c": 1.0}, {"c": -2.0}]
TOL = 1e-7


def solve(c=4.0):
    return (-1.0,)


def check(c=4.0):
    return fit(lambda x: math.tan(c + math.log(x)) / x, [lambda x: math.log(abs(math.cos(c + math.log(x))))], 1.0, [1.0 + (1.4 - 1.0) * i / 10 for i in range(1, 11)])


ANSWER = solve()
