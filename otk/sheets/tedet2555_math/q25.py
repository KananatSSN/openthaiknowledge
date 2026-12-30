"""ข้อ 25 — Out are 5 numbers 3k², 10 squares and 4 numbers 5k².

``check`` tests each number; n is the 100."""
from math import isqrt

PARAMS = {'n': 100}
ANSWER = 81
VARIANTS = [{'n': 80}]


def solve(n=100):
    return n - isqrt(n // 3) - isqrt(n) - isqrt(n // 5)


def check(n=100):
    return sum(all(isqrt(m * x) ** 2 != m * x for m in (3, 4, 5)) for x in range(1, n + 1))

