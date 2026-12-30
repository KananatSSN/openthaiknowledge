"""ข้อ 30 — Every step count is the sum of the two before it: 1, 2, 3, 5, …, 144.

``check`` chooses the places of the double steps; n is the 11."""
from math import comb

PARAMS = {'n': 11}
ANSWER = 144
VARIANTS = [{'n': 8}]


def solve(n=11):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def check(n=11):
    return sum(comb(n - k, k) for k in range(n // 2 + 1))
