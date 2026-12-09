"""ข้อ 15 — y = e·e^{cot √x} + log_b(x^{2016} − 1) (b = 3, x > 1): y′ = −e^{1 + cot √x}csc²(√x)/(2√x) + 2016x^{2015}/((x^{2016} − 1) ln b).

The answer is y′ at x = 1.02, 1.03, 1.05. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 3.0}
XS = (1.02, 1.03, 1.05)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 5.0}]
TOL = 1e-6


def _y(b=3.0):
    return lambda x: math.e * math.exp(1 / math.tan(math.sqrt(x))) + math.log(x ** 2016 - 1) / math.log(b)


def solve(b=3.0):
    return tuple(-math.exp(1 + 1 / math.tan(math.sqrt(x))) / (math.sin(math.sqrt(x)) ** 2 * 2 * math.sqrt(x)) + 2016 * x ** 2015 / ((x ** 2016 - 1) * math.log(b)) for x in XS)


def check(b=3.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
