"""ข้อ 29 — 54, 74 and 76 change places.

``check`` counts the pairs in the wrong order; n is the number."""
from itertools import combinations

PARAMS = {'n': 5746}
ANSWER = 3
VARIANTS = [{'n': 6753}]


def solve(n=5746):
    d, swaps = [int(c) for c in str(n)], 0
    for _ in d:
        for i in range(len(d) - 1):
            if d[i] > d[i + 1]:
                d[i], d[i + 1] = d[i + 1], d[i]
                swaps += 1
    return swaps


def check(n=5746):
    return sum(a > b for a, b in combinations(str(n), 2))

