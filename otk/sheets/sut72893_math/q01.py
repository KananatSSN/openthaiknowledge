"""ข้อ 1 — ∫ cot(kx) dx (k = 1) = ln|sin kx|/k + c: option 3. The answer is the tuple of correct options.

``solve`` keeps the options that differ from the antiderivative by a constant; ``check`` keeps those whose
numeric derivative is the integrand.
"""

import math

from ._anti import by_constant, by_derivative

PARAMS = {"k": 1.0}
ANSWER = (3,)
VARIANTS = [{"k": 2.0}, {"k": 0.5}, {"k": 3.0}]
XS = (0.2, 0.5, 0.9, 1.3)


def _options(k=1.0):
    return {1: lambda x: math.log(abs(1 / math.cos(k * x))), 2: lambda x: -math.log(abs(1 / math.cos(k * x))),
            3: lambda x: math.log(abs(math.sin(k * x))) / k, 4: lambda x: math.log(abs(math.cos(k * x))),
            5: lambda x: -math.log(abs(math.cos(k * x)))}


def solve(k=1.0):
    return by_constant(_options(k), lambda x: math.log(abs(math.sin(k * x))) / k, XS)


def check(k=1.0):
    return by_derivative(_options(k), lambda x: 1 / math.tan(k * x), XS)
