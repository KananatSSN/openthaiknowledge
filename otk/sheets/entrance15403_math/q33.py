"""ข้อ 33 — 3/6 + 8 = 17/2.

``check`` takes far terms."""
from fractions import Fraction as F

PARAMS = {'c': 3}                               # cn²
ANSWER = F(17, 2)
VARIANTS = [{'c': 0}]


def solve(c=3):
    return F(c, 6) + 8


def check(c=3):
    n = 10 ** 12
    return round((c * n * n - 2 * n + 5) / (6 * n * n) + 8, 9)
