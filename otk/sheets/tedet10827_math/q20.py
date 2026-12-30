"""ข้อ 20 — 10 yellow and 45 − 10 = 35 red bands.

``check`` puts a band around every pair; n is the 10 sticks."""
from itertools import combinations

PARAMS = {'n': 10}
ANSWER = 25
VARIANTS = [{'n': 12}]


def solve(n=10):
    return n * (n - 1) // 2 - 2 * n


def check(n=10):
    yellow = red = 0
    for a, b in combinations(range(n), 2):
        if (b - a) % n in (1, n - 1):
            yellow += 1
        else:
            red += 1
    return abs(red - yellow)

