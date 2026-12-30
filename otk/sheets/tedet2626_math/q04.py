"""ข้อ 4 — The 5 with each even card.

``check`` multiplies all pairs; c lists the cards."""
from itertools import combinations

PARAMS = {'c': (1, 6, 5, 2, 3, 8)}
ANSWER = 3
VARIANTS = [{'c': (1, 6, 5, 2, 4, 8)}]


def solve(c=(1, 6, 5, 2, 3, 8)):
    return sum(v % 2 == 0 for v in c) * c.count(5)


def check(c=(1, 6, 5, 2, 3, 8)):
    return sum(a * b % 10 == 0 for a, b in combinations(c, 2))

