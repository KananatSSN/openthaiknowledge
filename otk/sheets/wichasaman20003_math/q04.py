"""ข้อ 4 — log_(a²) b = ½ log_a b = 5 gives log_a b = 10, so log_(b²) a = 1/(2 · 10) = 1/20.

The answer is log_(b^q) a for log_(a^p) b = k. ``check`` picks a = 2, b = a^(pk) and uses ``math.log``."""

import math
from fractions import Fraction

PARAMS = {'p': 2, 'q': 2, 'k': 5}
ANSWER = Fraction(1, 20)
VARIANTS = [{'k': 3}, {'p': 3, 'q': 1, 'k': 2}, {'p': 1, 'q': 4, 'k': Fraction(1, 2)}]


def solve(p=2, q=2, k=5):
    return 1 / (q * p * Fraction(k))


def check(p=2, q=2, k=5):
    a = 2.0
    b = a ** (p * float(k))
    assert abs(math.log(b, a ** p) - float(k)) < 1e-9
    return math.log(a, b ** q)
