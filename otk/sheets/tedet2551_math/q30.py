"""ข้อ 30 — 496 pairs fill 31 diagonals, so the pair is (4, 29).

``check`` walks along the diagonals; n is the 500."""
from math import isqrt

PARAMS = {'n': 500}
ANSWER = 116
VARIANTS = [{'n': 300}]


def solve(n=500):
    k = (isqrt(8 * n - 7) - 1) // 2
    a = n - k * (k + 1) // 2
    return a * (k + 2 - a)


def check(n=500):
    a = b = 1
    for _ in range(n - 1):
        a, b = (a + 1, b - 1) if b > 1 else (1, a + 1)
    return a * b
