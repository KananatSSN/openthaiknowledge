"""ข้อ 2 — ∫ sec(x/k₀) dx (k₀ = 2) = k₀ ln|sec(x/k₀) + tan(x/k₀)| + c: option 3 (options 1, 3 and 5 differ in the factor k₀; with k₀ = 1 option 1 is right).

The answer is the tuple of correct options. ``solve`` keeps the options that differ from the antiderivative by a
constant; ``check`` keeps those whose numeric derivative is the integrand.
"""

import math

from otk.sheets.sut72895_math._opts import by_constant, by_derivative

PARAMS = {"k": 2.0}
ANSWER = (3,)
VARIANTS = [{"k": 1.0}, {"k": 0.5}, {"k": 4.0}]
XS = (-0.9, 0.1, 0.6, 1.2)


def _options(k=2.0):
    return {1: lambda x: math.log(abs(1 / math.cos(x / k) + math.tan(x / k))), 2: lambda x: math.tan(x / k) / math.cos(x / k),
            3: lambda x: 2 * math.log(abs(1 / math.cos(x / k) + math.tan(x / k))),
            4: lambda x: 2 * math.tan(x / k) / math.cos(x / k), 5: lambda x: 0.5 * math.log(abs(1 / math.cos(x / k) + math.tan(x / k)))}


def solve(k=2.0):
    return by_constant(_options(k), lambda x: k * math.log(abs(1 / math.cos(x / k) + math.tan(x / k))), XS)


def check(k=2.0):
    return by_derivative(_options(k), lambda x: 1 / math.cos(x / k), XS)
