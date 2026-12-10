"""ข้อ 31 — L{e^{ax} cos(bx)} (a = 2, b = 2) = (s − a)/(s² − 2as + a² + b²) = (s − 2)/(s² − 4s + 8).

The answer is ((1, −a), (1, −2a, a² + b²)). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 2.0, "b": 2.0}
ANSWER = ((1.0, -2.0), (1.0, -4.0, 8.0))
VARIANTS = [{"a": -1.0}, {"b": 3.0}, {"a": 0.0, "b": 1.0}]
TOL = 1e-6


def solve(a=2.0, b=2.0):
    return ((1.0, -a), (1.0, -2 * a, a * a + b * b))


def check(a=2.0, b=2.0):
    values = [(s, laplace(lambda t: math.exp(a * t) * math.cos(b * t), s)) for s in (abs(a) + 1.0 + 0.5 * j for j in range(5))]
    return rational_fit(values, 1, 2)
