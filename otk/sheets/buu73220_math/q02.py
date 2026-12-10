"""ข้อ 2 — ∫ f(u)du = F(u) = b^{tan(u³)} + c (b = 2): with u = sin x, ∫ cos x f(sin x) dx = F(sin x) + C = 2^{tan(sin³x)} + C.

The answer is ∫₀ˣ cos t f(sin t) dt = F(sin x) − F(0) at x = 0.5, 1.0. ``check`` integrates by Gauss quadrature with f = F′
taken by central differences.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 2.0}
XS = (0.5, 1.0)
ANSWER = tuple(2 ** math.tan(math.sin(x) ** 3) - 1 for x in XS)
VARIANTS = [{"b": 3.0}, {"b": 0.5}, {"b": 10.0}]
TOL = 1e-8


def _big_f(b, u):
    return b ** math.tan(u ** 3)


def solve(b=2.0):
    return tuple(_big_f(b, math.sin(x)) - _big_f(b, 0.0) for x in XS)


def check(b=2.0):
    h = 1e-5

    def f(u):
        return (_big_f(b, u + h) - _big_f(b, u - h)) / (2 * h)

    return tuple(gauss(lambda t: math.cos(t) * f(math.sin(t)), 0.0, x) for x in XS)
