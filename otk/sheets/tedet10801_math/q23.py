"""ข้อ 23 — Digits with the sum 4.

``check`` shares out the four blocks; n is the number of blocks."""
from itertools import combinations_with_replacement

PARAMS = {'n': 4}
ANSWER = 20
VARIANTS = [{'n': 3}]


def solve(n=4):
    return sum(sum(int(c) for c in str(x)) == n for x in range(1000, 10000))


def check(n=4):
    return len({1000 + sum(t) for t in combinations_with_replacement((1000, 100, 10, 1), n - 1)})

