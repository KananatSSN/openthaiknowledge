"""ข้อ 18 — ∫ 1/√(x² − a²) dx (a = 1) = ln|x + √(x² − a²)| + c: option 5. Options 1–3 (inverse trigonometric functions) are not defined for x > 1 and are left out; for the
check, two more candidates are added: 6 = arccosh(x/a) (also correct, it differs by a constant), 7 = ln|x + √(x² + a²)|
(wrong). The answer is the tuple of correct candidates: (5, 6).

``solve`` keeps the options that differ from the antiderivative by a constant; ``check`` keeps those whose
numeric derivative is the integrand.
"""

import math

from ._anti import by_constant, by_derivative

PARAMS = {"a": 1.0}
ANSWER = (5, 6)
VARIANTS = [{"a": 2.0}, {"a": 0.5}, {"a": 3.0}]
XS = (1.2, 1.7, 2.5, 4.0)  # in units of a


def _options(a=1.0):
    return {4: lambda x: math.log(abs(x - math.sqrt(x * x - a * a))), 5: lambda x: math.log(abs(x + math.sqrt(x * x - a * a))),
            6: lambda x: math.acosh(x / a), 7: lambda x: math.log(abs(x + math.sqrt(x * x + a * a)))}


def solve(a=1.0):
    return by_constant(_options(a), lambda x: math.log(x + math.sqrt(x * x - a * a)), [a * t for t in XS])


def check(a=1.0):
    return by_derivative(_options(a), lambda x: 1 / math.sqrt(x * x - a * a), [a * t for t in XS])
