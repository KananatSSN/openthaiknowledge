"""ข้อ 45 — four different digits: 24; one pair and two others: 4·3·12 = 144; two pairs: 6·6 = 36. Together 204.

There are two cards of each of n digits. ``check`` lists the numbers."""
from itertools import permutations
from math import comb, perm

PARAMS = {'n': 4}
ANSWER = 204
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 5}]


def solve(n):
    return perm(n, 4) + n * comb(n - 1, 2) * 12 + comb(n, 2) * 6


def check(n):
    return len(set(permutations([d for d in range(1, n + 1) for _ in (0, 1)], 4)))
