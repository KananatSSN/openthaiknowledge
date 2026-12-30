"""ข้อ 28 — The Fibonacci numbers 1, 2, 3, 5, …, 55.

``check`` counts by the number of days with two pills; n is the number of pills."""
from math import comb

PARAMS = {'n': 9}
ANSWER = 55
VARIANTS = [{'n': 8}]


def solve(n=9):
    a, b = 1, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def check(n=9):
    return sum(comb(n - k, k) for k in range(n // 2 + 1))

