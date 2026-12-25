"""ข้อ 1 — A has at most 3 of the 8 members: 1 + 8 + 28 + 56 = 93.

``n`` is the size of the universe. ``check`` goes through all subsets."""
from math import comb

PARAMS = {'n': 8}
ANSWER = 93
VARIANTS = [{'n': 5}, {'n': 6}, {'n': 11}]


def solve(n):
    return (2 ** n - (comb(n, n // 2) if n % 2 == 0 else 0)) // 2


def check(n):
    return sum(m.bit_count() < n - m.bit_count() for m in range(2 ** n))
