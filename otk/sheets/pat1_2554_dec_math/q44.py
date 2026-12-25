"""ข้อ 44 — 1 to 15 has five numbers of each remainder. Adding over the choices whose remainders add to 0 gives 1001 (a third of
C(15, 5) = 3003).

The numbers are 1 to n and ``k`` are chosen. ``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'n': 15, 'k': 5}
ANSWER = 1001
VARIANTS = [{'k': 3}, {'n': 10, 'k': 4}, {'n': 12, 'k': 6}]


def solve(n, k):
    zero, one, two = n // 3, (n + 2) // 3, (n + 1) // 3
    return sum(comb(one, i) * comb(two, j) * comb(zero, k - i - j) for i in range(k + 1) for j in range(k - i + 1)
               if (i + 2 * j) % 3 == 0)


def check(n, k):
    return sum(sum(c) % 3 == 0 for c in combinations(range(1, n + 1), k))
