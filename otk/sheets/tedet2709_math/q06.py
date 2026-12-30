"""ข้อ 6 — 9 corners have 27 diagonals, 12 have 54.

``check`` counts the pairs of corners that are not neighbours; k is the 2."""
from itertools import combinations

PARAMS = {'k': 2}
ANSWER = 12
VARIANTS = [{'k': 5}]


def solve(k=2):
    return next(n for n in range(4, 99) if n * (n - 3) // 2 == k * 27)


def check(k=2):
    count = lambda n: sum((b - a) % n not in (1, n - 1) for a, b in combinations(range(n), 2))
    return next(n for n in range(4, 60) if count(n) == k * count(9))

