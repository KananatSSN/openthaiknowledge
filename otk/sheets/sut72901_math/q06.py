"""ข้อ 6 — ∫ 1/(x² + 2x + 2) dx: option 4. The variants shift the whole problem to x − s.

The answer is the tuple of correct options. ``solve`` keeps the options that differ from the antiderivative by a
constant; ``check`` keeps those whose numeric derivative is the integrand.
"""

import math

from otk.sheets.sut72895_math._opts import by_constant, by_derivative

PARAMS = {"s": 0.0}
ANSWER = (4,)
VARIANTS = [{"s": 1.0}, {"s": -2.5}, {"s": 0.25}]
XS = (-0.37, 0.41, 0.77, 4.6, 5.3)


def _options(s):
    raw = {1: lambda x: -1 / (x + 1), 2: lambda x: 1 / (x + 1), 3: lambda x: math.log(abs(x + 1)), 4: lambda x: math.atan(x + 1),
            5: lambda x: -1 / x + 2 * math.log(abs(x)) + x}
    return {k: (lambda x, f=f: f(x - s)) for k, f in raw.items()}


def solve(s=0.0):
    return by_constant(_options(s), lambda x: (lambda x: math.atan(x + 1))(x - s), [x + s for x in XS])


def check(s=0.0):
    return by_derivative(_options(s), lambda x: 1 / ((lambda x: x * x + 2 * x + 2)(x - s)), [x + s for x in XS])
