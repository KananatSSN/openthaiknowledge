"""ข้อ 30 — L{e^{ax} − cos(bx)} (a = 1, b = 1) = (a s + b²)/((s − a)(s² + b²)) = (s + 1)/(s³ − s² + s − 1).

The answer is ((a, b²), (1, −a, b², −ab²)). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = ((1.0, 1.0), (1.0, -1.0, 1.0, -1.0))
VARIANTS = [{"a": 2.0}, {"b": 2.0}, {"a": -1.0, "b": 3.0}]
TOL = 1e-6


def solve(a=1.0, b=1.0):
    return ((a, b * b), (1.0, -a, b * b, -a * b * b))


def check(a=1.0, b=1.0):
    values = [(s, laplace(lambda t: math.exp(a * t) - math.cos(b * t), s)) for s in (abs(a) + 1.0 + 0.5 * j for j in range(6))]
    return rational_fit(values, 1, 3)
