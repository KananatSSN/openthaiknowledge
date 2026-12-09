"""ข้อ 3 — ∫ (x^{4/3} − 2 sin x + 5/x + 2ˣ + sec x) dx = (3/7)x^{7/3} + 2cos x + 5 ln|x| + 2ˣ/ln 2 + ln|sec x + tan x| + C.

The answer is the coefficients on (x^{7/3}, cos x, ln x, 2ˣ, ln(sec x + tan x)). ``check`` fits quadrature values of the integrand on that basis (buu73214 ``_anti``).
"""

import math

from otk.sheets.buu73214_math._anti import fit

PARAMS = {"p": 4 / 3}
VARIANTS = [{"p": 1.0}, {"p": 0.5}, {"p": 2.5}]
TOL = 1e-7


def solve(p=4 / 3):
    return (1 / (p + 1), 2.0, 5.0, 1 / math.log(2), 1.0)


def check(p=4 / 3):
    return fit(lambda x: x ** p - 2 * math.sin(x) + 5 / x + 2 ** x + 1 / math.cos(x), [lambda x: x ** (p + 1), math.cos, math.log, lambda x: 2 ** x, lambda x: math.log(1 / math.cos(x) + math.tan(x))], 0.2, [0.2 + (1.4 - 0.2) * i / 10 for i in range(1, 11)])


ANSWER = solve()
