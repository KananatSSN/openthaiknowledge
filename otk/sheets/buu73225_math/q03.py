"""ข้อ 3 — lim_{x→3⁺} f with f = (k x − 3k)/(x − 3) for x > 3 (k = 2): the quotient is k for x > 3, so the limit is k = 2.

The answer is k. ``check`` evaluates the piecewise f just right of 3.
"""

import math

PARAMS = {"k": 2.0}
ANSWER = 2.0
VARIANTS = [{"k": 5.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-8


def solve(k=2.0):
    return k


def check(k=2.0):
    def f(x):
        if x <= 0:
            return 3 - x * x
        if x <= 3:
            return math.sqrt(x + 6) - 3
        return (k * x - 3 * k) / (x - 3)

    return f(3 + 1e-9)
