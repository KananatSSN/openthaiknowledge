"""ข้อ 45 — 10 even numbers and 7 (14 is even already): 11/20, which is not listed.

``check`` counts."""
from fractions import Fraction as F

PARAMS = {'n': 20}
ANSWER = F(11, 20)
VARIANTS = [{'n': 30}]


def solve(n=20):
    return F(n // 2 + n // 7 - n // 14, n)


def check(n=20):
    return F(sum(k % 2 == 0 or k % 7 == 0 for k in range(1, n + 1)), n)
