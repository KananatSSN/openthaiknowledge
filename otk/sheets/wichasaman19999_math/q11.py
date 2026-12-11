"""ข้อ 11 — 2x² + 1 > 0 and −x² + 2x − 1 = −(x − 1)² ≤ 0, so the left side is 2x² + 1 − (x − 1)² = x² + 2x; x² + 2x ≤ 15
gives −5 ≤ x ≤ 3: 9 integers.

The answer is how many integers satisfy |2x² + 1| − |−x² + 2x − 1| ≤ c. ``check`` tests every integer."""

import math

PARAMS = {'c': 15}
ANSWER = 9
VARIANTS = [{'c': 8}, {'c': 0}, {'c': 99}]


def solve(c=15):
    # x² + 2x − c ≤ 0  ⇔  −1 − √(1 + c) ≤ x ≤ −1 + √(1 + c)
    r = math.sqrt(1 + c)
    return math.floor(-1 + r + 1e-12) - math.ceil(-1 - r - 1e-12) + 1


def check(c=15):
    return sum(1 for x in range(-1000, 1001) if abs(2 * x * x + 1) - abs(-x * x + 2 * x - 1) <= c)
