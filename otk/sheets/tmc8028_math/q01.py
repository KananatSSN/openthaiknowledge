"""ข้อ 1 — 1 + 2 + ⋯ + 10 = 55 and 1/2 + 1/4 + ⋯ + 1/1024 + 1/1024 = 1: together 56.

``check`` adds the fractions; n is the number of mixed numbers."""
from fractions import Fraction

PARAMS = {'n': 10}
ANSWER = 56
VARIANTS = [{'n': 8}]


def solve(n=10):
    return n * (n + 1) // 2 + 1


def check(n=10):
    total = Fraction(1, 2 ** n)
    for k in range(1, n + 1):
        total += k + Fraction(1, 2 ** k)
    return float(total)

