"""ข้อ 26 — L{e^{ax}(b x + c x²)} (a = 1, b = 1, c = 1) = b/(s − a)² + 2c/(s − a)³ = (b s − ab + 2c)/(s − a)³.

= (s + 1)/(s³ − 3s² + 3s − 1). The answer is ((b, 2c − ab), (1, −3a, 3a², −a³)). ``check`` fits numeric transforms.
"""

import math

from otk.sheets._shared.calculus import laplace, rational_fit

PARAMS = {"a": 1.0, "b": 1.0, "c": 1.0}
ANSWER = ((1.0, 1.0), (1.0, -3.0, 3.0, -1.0))
VARIANTS = [{"a": -1.0}, {"b": 2.0}, {"c": 0.5, "a": 2.0}]
TOL = 1e-5


def solve(a=1.0, b=1.0, c=1.0):
    return ((b, 2 * c - a * b), (1.0, -3 * a, 3 * a * a, -a ** 3))


def check(a=1.0, b=1.0, c=1.0):
    values = [(s, laplace(lambda t: math.exp(a * t) * (b * t + c * t * t), s, cut=(4.0, 15.0, 60.0)))
              for s in (a + 1.5 + 0.5 * j for j in range(6))]
    return rational_fit(values, 1, 3)
