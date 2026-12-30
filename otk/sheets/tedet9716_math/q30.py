"""ข้อ 30 — 1 + c must be a square: 4, 9, …, 44².

``check`` looks for whole roots; n is the 2020."""
from math import isqrt

PARAMS = {'n': 2020}
ANSWER = 43
VARIANTS = [{'n': 500}]


def solve(n=2020):
    return isqrt(n + 1) - 1


def check(n=2020):
    return len({x * x - 2 * x for x in range(3, n + 3)} & set(range(1, n + 1)))
