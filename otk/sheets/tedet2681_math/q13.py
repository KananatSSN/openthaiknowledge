"""ข้อ 13 — 12 numbers begin with 9, so the 8th that begins with 7.

``check`` counts down from 999; k is the place."""
from itertools import permutations

PARAMS = {'k': 20}
ANSWER = 735
VARIANTS = [{'k': 30}]


def solve(k=20):
    return sorted((100 * a + 10 * b + c for a, b, c in permutations((1, 3, 5, 7, 9), 3)), reverse=True)[k - 1]


def check(k=20):
    n = 1000
    while k:
        n -= 1
        if len(set(str(n))) == 3 and set(str(n)) <= set('13579'):
            k -= 1
    return n

