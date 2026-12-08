"""ข้อ 9 — ∫_{−b}^{b} 1/(x² − a²) dx (a = 2, b = 1) = (1/2a)·2 ln((a − b)/(a + b)) = ln(1/√3).

``check`` integrates numerically with Gauss–Legendre.
"""

import math

from otk.sheets._shared.calculus import gauss

PARAMS = {"a": 2.0, "b": 1.0}
ANSWER = math.log(1 / math.sqrt(3))
VARIANTS = [{"b": 0.5}, {"a": 3.0}, {"a": 4.0, "b": 2.0}]


def solve(a=2.0, b=1.0):
    return math.log((a - b) / (a + b)) / a


def check(a=2.0, b=1.0):
    return gauss(lambda x: 1 / (x * x - a * a), -b, b)
