"""ข้อ 27 — the two mixed rooms are filled in turn, 4 · 4 and then 3 · 3; the four left pair up in one way.

This tells the two mixed rooms apart, as the key does; with rooms that are all alike it would be 72.
``check`` puts the players in the two rooms one by one."""
from itertools import permutations

PARAMS = {'n': 4}                               # players from each side
ANSWER = 144
VARIANTS = [{'n': 2}, {'n': 3}]


def solve(n=4):
    return n * n * (n - 1) ** 2


def check(n=4):
    people = [('p', i) for i in range(n)] + [('b', i) for i in range(n)]
    seen = set()
    for a, b, c, d in permutations(people, 4):
        if a[0] != b[0] and c[0] != d[0]:
            seen.add((frozenset((a, b)), frozenset((c, d))))
    return len(seen)
