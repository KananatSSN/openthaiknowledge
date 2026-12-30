"""ข้อ 14 — Only 2 can stand first.

``check`` makes all numbers; d lists the cards."""
from itertools import permutations

PARAMS = {'d': (2, 0, 7, 6)}
ANSWER = 6
VARIANTS = [{'d': (2, 0, 7, 5)}]


def solve(d=(2, 0, 7, 6)):
    return 6 * sum(0 < v < 6 for v in d)


def check(d=(2, 0, 7, 6)):
    return sum(1000 <= int(''.join(map(str, p))) < 6000 for p in permutations(d))

