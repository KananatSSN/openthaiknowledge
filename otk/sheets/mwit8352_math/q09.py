"""ข้อ 9 — p ◆ q with p = x + y, q = y − x is x² + y² = (p² + q²)/2: 17 ◆ 31 = (289 + 961)/2 = 625, √625 = 25.

The answer is √(p ◆ q). ``check`` solves for x, y and squares.
"""

import math

PARAMS = {"p": 17, "q": 31}
ANSWER = 25.0
VARIANTS = [{"p": 7, "q": 1}, {"p": 10, "q": 10}, {"p": 3, "q": 4}]
TOL = 1e-12


def solve(p=17, q=31):
    return math.sqrt((p * p + q * q) / 2)


def check(p=17, q=31):
    x, y = (p - q) / 2, (p + q) / 2
    return math.sqrt(x * x + y * y)
