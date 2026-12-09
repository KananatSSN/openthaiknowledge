"""ข้อ 2.2 (digest 12) — 1 + √(n² + c) − n (c = 1) = 1 + c/(√(n² + c) + n) → 1: converges to 1.

The answer is ("converges", 1). ``check`` evaluates in the rationalized form at n = 10¹².
"""

import math

PARAMS = {"c": 1.0}
ANSWER = ("converges", 1.0)
VARIANTS = [{"c": 0.0}, {"c": 4.0}, {"c": 100.0}]
TOL = 1e-8


def solve(c=1.0):
    return ("converges", 1.0)


def check(c=1.0):
    n = 1e12
    return ("converges", 1 + c / (math.sqrt(n * n + c) + n))
