"""ข้อ 29 — All yellow and all blue balls may come first.

``check`` looks for bad draws; t is the number of balls that is enough."""
from itertools import combinations

PARAMS = {'t': 15}
ANSWER = 10
VARIANTS = [{'t': 17}]


def solve(t=15):
    return t - 1 - 4


def check(t=15):
    for y in range(1, 99):
        c = (3, 4, y)
        bad = max(a + b for a, b in combinations(c, 2))
        if bad + 1 == t:
            return y

