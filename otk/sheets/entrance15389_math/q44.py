"""ข้อ 44 — x² − kx + 4k = 0 has one root when k² = 16k.

``check`` finds the lowest gap between the curves for each n."""
from fractions import Fraction as F

PARAMS = {'c': 4}                               # x − y = c
ANSWER = 16
VARIANTS = [{'c': 3}, {'c': 1}]


def solve(c=4):
    return 4 * c


def check(c=4):
    for n in range(1, 200):
        gaps = [F(x * x, 4 * n) - F(x, 2) + c for x in range(-2 * n, 4 * n)]        # x in halves
        if gaps.count(0) == 1 and min(gaps) == 0:
            return n
