"""ข้อ 9 — the three subject blocks stack in 3! ways and each block orders itself: 3! · 2! · 3! · 3! = 432.

The answer is how many stacks keep every subject together. ``check`` tries every order of the books."""

from itertools import permutations
from math import factorial, prod

PARAMS = {'sizes': (2, 3, 3)}
ANSWER = 432
VARIANTS = [{'sizes': (1, 2, 3)}, {'sizes': (2, 2, 2)}, {'sizes': (4, 3)}]


def solve(sizes=(2, 3, 3)):
    return factorial(len(sizes)) * prod(factorial(s) for s in sizes)


def check(sizes=(2, 3, 3)):
    books = [(g, i) for g, s in enumerate(sizes) for i in range(s)]
    ok = 0
    for order in permutations(books):
        groups = [g for g, _ in order]
        runs = sum(1 for a, b in zip(groups, groups[1:]) if a != b) + 1
        ok += runs == len(sizes)
    return ok
