"""ข้อ 46 — S = 10 + 330 + 6660 + 66660 = 73660, and its digits add to 22: the remainder is 4.

The digits are 1 to ``m`` and 9 is ``k``. ``check`` lists the numbers."""
from itertools import permutations
from math import perm

PARAMS = {'m': 4, 'k': 9}
ANSWER = 4
VARIANTS = [{'m': 3}, {'m': 5}, {'k': 7}]


def solve(m, k):
    digits = m * (m + 1) // 2
    return sum(digits * perm(m - 1, n - 1) * (10 ** n - 1) // 9 for n in range(1, m + 1)) % k


def check(m, k):
    return sum(int(''.join(p)) for n in range(1, m + 1) for p in permutations('123456789'[:m], n)) % k
