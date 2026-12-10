"""ข้อ 20 — y = (arctan x)^{ln x}: ln y = ln x·ln(arctan x), so y′ = y(ln(arctan x)/x + ln x/((1 + x²)arctan x)).

The answer is y′ at x = 2, 3. ``check`` differences y numerically.
"""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {"k": 1.0}
XS = (2.0, 3.0)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": -1.0}]
TOL = 1e-7


def solve(k=1.0):
    """y = (arctan x)^{k ln x}."""
    out = []
    for x in XS:
        a = math.atan(x)
        y = a ** (k * math.log(x))
        out.append(y * k * (math.log(a) / x + math.log(x) / ((1 + x * x) * a)))
    return tuple(out)


def check(k=1.0):
    return tuple(deriv(lambda x: math.atan(x) ** (k * math.log(x)), x) for x in XS)


ANSWER = solve()
