"""ข้อ 13 — 11, 15 or 19.

``check`` uses pairs of equal sums; n lists the numbers."""
from itertools import permutations

PARAMS = {'n': (11, 13, 15, 17, 19)}
ANSWER = 8
VARIANTS = [{'n': (3, 6, 9, 12, 15)}]


def solve(n=(11, 13, 15, 17, 19)):
    good = {x for a, b, x, c, d in permutations(n) if a + b == c + d}
    return max(good) - min(good)


def check(n=(11, 13, 15, 17, 19)):
    good = []
    for x in n:
        rest = sorted(set(n) - {x})
        if rest[0] + rest[3] == rest[1] + rest[2]:
            good.append(x)
    return good[-1] - good[0]

