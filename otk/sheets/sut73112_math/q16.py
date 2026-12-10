"""ข้อ 16 — L{cos(bx) − e^{−ax}} (a = 1, b = 1).

s/(s² + b²) − 1/(s + a) = (a s − b²)/(s³ + a s² + b² s + a b²) = (s − 1)/(s³ + s² + s + 1).
The answer is ((a, −b²), (1, a, b², ab²)). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 1.0, "b": 1.0}
ANSWER = ((1.0, -1.0), (1.0, 1.0, 1.0, 1.0))
VARIANTS = [{"a": 2.0}, {"b": 2.0}, {"a": 3.0, "b": 0.5}]
TOL = 1e-6


def solve(a=1.0, b=1.0):
    return ((a, -b * b), (1.0, a, b * b, a * b * b))


def check(a=1.0, b=1.0):
    values = [(s, laplace(lambda t: math.cos(b * t) - math.exp(-a * t), s)) for s in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5)]
    return rational_fit(values, 1, 3)
