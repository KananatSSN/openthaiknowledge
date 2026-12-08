"""ข้อ 18 — L{e^{−ax} sin(bx)} (a = 2, b = 2) = b/((s + a)² + b²) = 2/(s² + 4s + 8).

The answer is ((b,), (1, 2a, a² + b²)) = ((2,), (1, 4, 8)). ``check`` integrates the
transform numerically and fits the rational form.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 2.0, "b": 2.0}
ANSWER = ((2.0,), (1.0, 4.0, 8.0))
VARIANTS = [{"a": 1.0}, {"b": 3.0}, {"a": -1.0, "b": 1.0}]
TOL = 1e-6


def solve(a=2.0, b=2.0):
    return ((b,), (1.0, 2 * a, a * a + b * b))


def check(a=2.0, b=2.0):
    values = [(s, laplace(lambda t: math.exp(-a * t) * math.sin(b * t), s)) for s in (abs(a) + 1.0, abs(a) + 2.0, abs(a) + 3.0, abs(a) + 4.0)]
    return rational_fit(values, 0)
