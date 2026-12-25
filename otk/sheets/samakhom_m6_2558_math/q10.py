"""ข้อ 10 — from the shortest on, the front row must never have fewer people than the back row: C(8, 4)/5 = 14.

``n`` is the number in each row. ``check`` tries every choice of the front row."""
from itertools import combinations
from math import comb

PARAMS = {'n': 4}
ANSWER = 14
VARIANTS = [{'n': 2}, {'n': 3}, {'n': 6}]


def solve(n):
    return comb(2 * n, n) // (n + 1)


def check(n):
    count = 0
    for front in combinations(range(2 * n), n):
        back = [k for k in range(2 * n) if k not in front]
        count += all(f < b for f, b in zip(front, back))
    return count
