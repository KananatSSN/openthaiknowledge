"""ข้อ 41 — a = 0: b + c + d = 4 in C(6, 2) = 15 ways; a = 1: C(4, 2) = 6; a = 2: 1. Together 22.

2 is ``k`` and 4 ``n``. ``check`` lists the coefficients."""
from itertools import product
from math import comb

PARAMS = {'k': 2, 'n': 4}
ANSWER = 22
VARIANTS = [{'n': 7}, {'k': 3}, {'k': 1, 'n': 5}]


def solve(k, n):
    return sum(comb(n - k * a + 2, 2) for a in range(n // k + 1))


def check(k, n):
    return sum(k * a + b + c + d == n for a, b, c, d in product(range(n + 1), repeat=4))
