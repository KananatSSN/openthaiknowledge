"""ข้อ 14 — y = b^{cot 3x} + (tan x)⁷ + log_b(x^{2014} + 3) (b = 5): y′ = −3 ln b · b^{cot 3x}csc²3x + 7tan⁶x sec²x
+ 2014x^{2013}/((x^{2014} + 3) ln b).

The answer is y′ at x = 0.5, 0.8, 0.95. ``check`` differentiates y numerically (buu73217 ``_num.deriv``).
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"b": 5.0}
XS = (0.5, 0.8, 0.95)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 3.0}]
TOL = 1e-6


def _y(b=5.0):
    return lambda x: b ** (1 / math.tan(3 * x)) + math.tan(x) ** 7 + math.log(x ** 2014 + 3) / math.log(b)


def solve(b=5.0):
    return tuple(-3 * math.log(b) * b ** (1 / math.tan(3 * x)) / math.sin(3 * x) ** 2 + 7 * math.tan(x) ** 6 / math.cos(x) ** 2 + 2014 * x ** 2013 / ((x ** 2014 + 3) * math.log(b)) for x in XS)


def check(b=5.0):
    return tuple(deriv(_y(b), x) for x in XS)


ANSWER = solve()
