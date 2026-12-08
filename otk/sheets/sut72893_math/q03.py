"""ข้อ 3 — ∫ bˣ dx (b = 4) = bˣ/ln b + c: option 5 (with b = e, options 1, 4 and 5 coincide). The answer is the tuple of correct options.

``solve`` keeps the options that differ from the antiderivative by a constant; ``check`` keeps those whose
numeric derivative is the integrand.
"""

import math

from ._anti import by_constant, by_derivative

PARAMS = {"b": 4.0}
ANSWER = (5,)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": math.e}]
XS = (-1.0, 0.0, 0.7, 1.5)


def _options(b=4.0):
    return {1: lambda x: b ** x, 2: lambda x: math.log(b) * b ** x, 3: lambda x: b ** (x - 1),
            4: lambda x: b ** (x + 1) / b, 5: lambda x: b ** x / math.log(b)}


def solve(b=4.0):
    return by_constant(_options(b), lambda x: b ** x / math.log(b), XS)


def check(b=4.0):
    return by_derivative(_options(b), lambda x: b ** x, XS)
