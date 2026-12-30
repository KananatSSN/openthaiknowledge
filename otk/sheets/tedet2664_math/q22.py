"""ข้อ 22 — 6 begin with 5 and 6 with 6.

``check`` makes all numbers; d lists the cards."""
from itertools import permutations

PARAMS = {'d': (5, 3, 0, 6)}
ANSWER = 12
VARIANTS = [{'d': (5, 7, 0, 6)}]


def solve(d=(5, 3, 0, 6)):
    return sum(v >= 5 for v in d) * 6


def check(d=(5, 3, 0, 6)):
    return sum(int(''.join(map(str, p))) > 5000 for p in permutations(d))

