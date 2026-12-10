"""ข้อ 2.1 — √(x − 4) < 4 needs 4 ≤ x < 20, so the sum is 4 + 5 + … + 19 = 184.

The answer is the sum for −k < √(x − s) < k (k = 4, s = 4). ``check`` tests integers."""

PARAMS = {'k': 4, 's': 4}
ANSWER = 184
VARIANTS = [{'k': 3}, {'s': 1}, {'k': 5, 's': 2}]


def solve(k=4, s=4):
    lo, hi = max(s, 1), s + k * k - 1
    return (lo + hi) * (hi - lo + 1) // 2


def check(k=4, s=4):
    import math
    return sum(x for x in range(1, 10000) if x >= s and math.sqrt(x - s) < k)
