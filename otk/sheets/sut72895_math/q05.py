"""ข้อ 5 — ∫ 1/√(a² − x²) dx (a = 1) = sin⁻¹(x/a) + c: option 4. The answer is the tuple of correct options.

``solve`` compares each option with arcsin(x/a) up to a constant; ``check`` differentiates numerically.
"""

import math

from ._opts import by_constant, by_derivative

PARAMS = {"a": 1.0}
ANSWER = (4,)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
XS = (-0.6, -0.1, 0.3, 0.8)  # in units of a


def _options(a):
    return {1: lambda x: math.log(abs(x)), 2: lambda x: math.log(abs(1 - x * x)),
            3: lambda x: 0.5 * math.log(abs(1 - x * x)), 4: lambda x: math.asin(x / a), 5: lambda x: math.atan(x)}


def solve(a=1.0):
    return by_constant(_options(a), lambda x: math.asin(x / a), [a * t for t in XS])


def check(a=1.0):
    return by_derivative(_options(a), lambda x: 1 / math.sqrt(a * a - x * x), [a * t for t in XS])
