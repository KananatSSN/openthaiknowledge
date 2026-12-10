"""ข้อ 3 — 3A has three digits (34 ≤ A ≤ 333) and 4A four digits (A ≥ 250): A = 250…333, 84 numbers.

The answer is the count. ``check`` tests every A.
"""

import math

PARAMS = {"p": 3, "q": 4}
ANSWER = 84
VARIANTS = [{"p": 2, "q": 5}, {"q": 7}, {"p": 4, "q": 6}]


def solve(p=3, q=4):
    lo = max(math.ceil(100 / p), math.ceil(1000 / q))
    hi = min(999 // p, 9999 // q)
    return max(0, hi - lo + 1)


def check(p=3, q=4):
    return sum(1 for A in range(1, 10000) if len(str(p * A)) == 3 and len(str(q * A)) == 4)
