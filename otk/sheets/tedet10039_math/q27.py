"""ข้อ 27 — The others lack 32 points in all.

``check`` tries the number; m is the mean."""
from fractions import Fraction

PARAMS = {'m': 32}
ANSWER = 4
VARIANTS = [{'m': 34}]


def solve(m=32):
    known = {10: 1, 20: 3, 30: 5, 50: 2}
    return Fraction(sum((m - s) * k for s, k in known.items()), 40 - m)


def check(m=32):
    for n in range(1000):
        scores = [10] + [20] * 3 + [30] * 5 + [40] * n + [50] * 2
        if sum(scores) == m * len(scores):
            return n

