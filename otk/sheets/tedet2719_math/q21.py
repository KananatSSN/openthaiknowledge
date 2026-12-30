"""ข้อ 21 — The 100th factor is 100 − 100 = 0.

``check`` multiplies factor after factor; n is the number of factors."""
from math import prod

PARAMS = {'n': 100}
ANSWER = 0
VARIANTS = [{'n': 2}]


def solve(n=100):
    return 0 if n >= 100 else prod(range(100 - n, 100))


def check(n=100):
    value = 1
    for k in range(1, n + 1):
        value *= 100 - k
    return value

