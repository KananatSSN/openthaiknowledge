"""ข้อ 41 — 3·2 + 5·4 + 2·1 = 28.

``check`` lists the pairs of trips."""
from itertools import permutations

PARAMS = {'boats': (3, 5, 2)}
ANSWER = 28
VARIANTS = [{'boats': (3, 5, 3)}]


def solve(boats=(3, 5, 2)):
    return sum(b * (b - 1) for b in boats)


def check(boats=(3, 5, 2)):
    kinds = [i for i, b in enumerate(boats) for _ in range(b)]
    return sum(a == b for a, b in permutations(kinds, 2))
