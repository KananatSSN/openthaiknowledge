"""ข้อ 61 — ½ · ½ + ½ · 3/5.

``check`` lists the draws, 30 equal chances for each first ticket."""
from fractions import Fraction as F

PARAMS = {'n': 6}
ANSWER = 0.55
VARIANTS = [{'n': 4}, {'n': 10}]


def solve(n=6):
    return F(1, 4) + F(1, 2) * F(n // 2, n - 1)


def check(n=6):
    good = F(0)
    for a in range(1, n + 1):
        left = [b for b in range(1, n + 1) if a % 2 == 0 or b != a]
        good += F(sum(b % 2 == 0 for b in left), len(left) * n)
    return good
