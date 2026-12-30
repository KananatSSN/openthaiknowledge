"""ข้อ 13 — 479 − 157.

``check`` looks outwards from the aim; b lists the balls."""
from itertools import combinations

PARAMS = {'b': [157, 738, 930, 479]}
ANSWER = 322
VARIANTS = [{'b': [157, 738, 930, 469]}]


def solve(b=[157, 738, 930, 479]):
    return min((abs(x - y) for x, y in combinations(b, 2)), key=lambda d: abs(d - 300))


def check(b=[157, 738, 930, 479]):
    for far in range(999):
        for d in (300 - far, 300 + far):
            if any(x + d in b for x in b):
                return d
    return None

