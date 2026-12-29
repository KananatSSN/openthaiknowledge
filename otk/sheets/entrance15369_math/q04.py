"""ข้อ 4 — sums 4, 8 and 12 come up in 3 + 5 + 1 ways: 27/36.

``check`` rolls every pair."""
from fractions import Fraction as F

PARAMS = {'k': 4}
ANSWER = 0.75
VARIANTS = [{'k': 3}, {'k': 5}]


def solve(k=4):
    return 1 - F(sum(6 - abs(s - 7) for s in range(k, 13, k) if s >= 2), 36)


def check(k=4):
    return F(sum((a + b) % k != 0 for a in range(1, 7) for b in range(1, 7)), 36)
