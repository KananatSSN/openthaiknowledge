"""ข้อ 40 — each term is ⁴√(n + 1) − ⁴√n, so the sum is ⁴√10000 − 1 = 9.

9999 is ``n``. ``check`` adds the terms."""
import math

PARAMS = {'n': 9999}
ANSWER = 9
VARIANTS = [{'n': 15}, {'n': 80}, {'n': 255}]


def solve(n):
    return (n + 1) ** 0.25 - 1


def check(n):
    return math.fsum(1 / ((math.sqrt(k) + math.sqrt(k + 1)) * (k ** 0.25 + (k + 1) ** 0.25)) for k in range(1, n + 1))
