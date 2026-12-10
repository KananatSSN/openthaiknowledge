"""ข้อ 8 — y = (5x² + 2x)³/√(x² + 2x) = u³v^(−1/2): y′ = 3u²u′v^(−1/2) − ½u³v′v^(−3/2), which simplifies to
(5x² + 2x)²(25x³ + 59x² + 10x)/(x² + 2x)^(3/2).

The answer is y′ at x = 0.5, 1, 2 for u = ax² + bx. ``check`` differentiates y numerically."""

import math

from otk.sheets.buu73217_math._num import deriv

PARAMS = {'a': 5.0, 'b': 2.0}
VARIANTS = [{'a': 1.0}, {'b': -1.0}, {'a': 3.0, 'b': 4.0}]
TOL = 1e-6


def solve(a=5.0, b=2.0):
    return tuple(3 * (a * x * x + b * x) ** 2 * (2 * a * x + b) / math.sqrt(x * x + 2 * x) - 0.5 * (a * x * x + b * x) ** 3 * (2 * x + 2) / (x * x + 2 * x) ** 1.5 for x in (0.5, 1.0, 2.0))


def check(a=5.0, b=2.0):
    return tuple(deriv(lambda x: (a * x * x + b * x) ** 3 / math.sqrt(x * x + 2 * x), x) for x in (0.5, 1.0, 2.0))


ANSWER = solve()
