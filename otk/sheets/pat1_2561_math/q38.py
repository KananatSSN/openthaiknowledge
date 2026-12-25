"""ข้อ 38 — (n + 1)!·P(n + 2, n) = 2·(n + 2)!·n! simplifies to n + 1 = 4, so n = 3 and there are 7 people.

The multiple 2 is ``k`` (n + 1 = 2k). ``check`` lists every pattern of men's places for n = 1, 2, …, 8 and counts."""
from itertools import combinations
from math import factorial

PARAMS = {'k': 2}
ANSWER = 7
VARIANTS = [{'k': 1}, {'k': 3}, {'k': 4}]


def solve(k):
    return 2 * (2 * k - 1) + 1


def check(k):
    found = []
    for n in range(1, 9):
        apart = together = 0
        for men in combinations(range(2 * n + 1), n):
            gaps = [b - a for a, b in zip(men, men[1:])]
            apart += all(g > 1 for g in gaps)
            together += all(g == 1 for g in gaps)
        ways = factorial(n) * factorial(n + 1)
        if apart * ways == k * together * ways:
            found.append(2 * n + 1)
    return found[0] if len(found) == 1 else None
