"""ข้อ 1 — g(x) = ∫₃^{x²} √(sin(3t − 1)) dt: by the fundamental theorem and the chain rule, g′(x) = 2x √(sin(3x² − 1)).

The answer is g′ at x = 0.9, 1.0, 1.1. ``check`` differentiates g (computed by Gauss quadrature) by central differences.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 3.0, "b": 1.0}
XS = (0.9, 1.0, 1.1)
ANSWER = tuple(2 * x * math.sqrt(math.sin(3 * x * x - 1)) for x in XS)
VARIANTS = [{"a": 2.0}, {"b": 0.5}, {"a": 2.5, "b": 1.5}]
TOL = 1e-6


def solve(a=3.0, b=1.0):
    return tuple(2 * x * math.sqrt(math.sin(a * x * x - b)) for x in XS)


def check(a=3.0, b=1.0):
    def g(x):
        return gauss(lambda t: math.sqrt(math.sin(a * t - b)), 0.6, x * x)

    h = 1e-5
    return tuple((g(x + h) - g(x - h)) / (2 * h) for x in XS)
