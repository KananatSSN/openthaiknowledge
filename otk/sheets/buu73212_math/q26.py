"""ข้อ 26 — lim_{x→∞} x^{1/(a x − 1)} (a = 4): ln of it is ln x/(a x − 1) → 0, so the limit is 1.

The answer is 1. ``check`` evaluates at x = 10¹².
"""

import math

PARAMS = {"a": 4.0}
ANSWER = 1.0
VARIANTS = [{"a": 1.0}, {"a": 0.5}, {"a": 10.0}]
TOL = 1e-9


def solve(a=4.0):
    return 1.0


def check(a=4.0):
    x = 1e12
    return math.exp(math.log(x) / (a * x - 1))
