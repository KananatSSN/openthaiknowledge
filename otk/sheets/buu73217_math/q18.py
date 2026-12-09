"""ข้อ 18 — y = b^{sin x} + (tan x)ⁿ + π^{ln 4} (b = 3, n = 10): y′ = b^{sin x} ln b cos x + n(tan x)^{n−1}sec²x (the last
term is constant).

The answer is y′ at x = 0.2, 0.5, 0.8. ``check`` differentiates y numerically (``_num.deriv``).
"""

import math

from ._num import deriv

PARAMS = {"b": 3.0, "n": 10}
XS = (0.2, 0.5, 0.8)
VARIANTS = [{"b": 2.0}, {"n": 3}, {"b": 5.0, "n": 2}]
TOL = 1e-6


def _y(b=3.0, n=10):
    return lambda x: b ** math.sin(x) + math.tan(x) ** n + math.pi ** math.log(4)


def solve(b=3.0, n=10):
    return tuple(b ** math.sin(x) * math.log(b) * math.cos(x) + n * math.tan(x) ** (n - 1) / math.cos(x) ** 2 for x in XS)


def check(b=3.0, n=10):
    return tuple(deriv(_y(b, n), x) for x in XS)


ANSWER = solve()
