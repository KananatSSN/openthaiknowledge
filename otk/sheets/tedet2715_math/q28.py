"""ข้อ 28 — Six squares stay white, one in every row and column and on both diagonals.

``check`` tries which square stays white in each row; n is the size."""
from itertools import permutations

PARAMS = {'n': 6}
ANSWER = 30
VARIANTS = [{'n': 5}]


def solve(n=6):
    return n * n - n


def check(n=6):
    for p in permutations(range(n)):          # fewer than n white squares leave a full row
        if any(p[r] == r for r in range(n)) and any(p[r] == n - 1 - r for r in range(n)):
            return sum(p[r] != c for r in range(n) for c in range(n))

