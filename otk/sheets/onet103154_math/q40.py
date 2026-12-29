"""ข้อ 40 — The third card beats the sum only for 0 + 1 < 2, 0 + 1 < 3 and 0 + 2 < 3, each in two orders: 6 of 24.

``check`` lists the draws in order."""
from itertools import combinations, permutations
from math import perm

PARAMS = {'cards': (0, 1, 2, 3)}
ANSWER = 0.25
VARIANTS = [{'cards': (0, 1, 2, 3, 4)}, {'cards': (1, 2, 3, 4)}]


def solve(cards=(0, 1, 2, 3)):
    good = sum(2 for a, b in combinations(cards, 2) for c in cards if c not in (a, b) and a + b < c)
    return good / perm(len(cards), 3)


def check(cards=(0, 1, 2, 3)):
    draws = list(permutations(cards, 3))
    return sum(a + b < c for a, b, c in draws) / len(draws)
