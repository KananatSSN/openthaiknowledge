"""ข้อ 22 — a first digit A leaves C(A, 2) choices for B > C: 10 + 15 + 21 + 28 + 36 = 110 for A = 5, …, 9.

The number must be greater than 100·``first``. ``check`` tests every three-digit number."""
from math import comb

PARAMS = {'first': 5}
ANSWER = 110
VARIANTS = [{'first': 3}, {'first': 7}, {'first': 1}]


def solve(first):
    return sum(comb(a, 2) for a in range(first, 10))


def check(first):
    return sum(n // 100 > n // 10 % 10 > n % 10 for n in range(100 * first + 1, 1000))
