"""ข้อ 27 — 3/6 for the first person at table one, then 3/5 for the other at table two: 0.3.

``check`` lists the ways to choose who sits at table one."""
from itertools import combinations

PARAMS = {'a': 3, 'b': 3}
ANSWER = 0.3
VARIANTS = [{'a': 4, 'b': 2}, {'a': 2, 'b': 3}]


def solve(a=3, b=3):
    return a / (a + b) * b / (a + b - 1)


def check(a=3, b=3):
    rows = list(combinations(range(a + b), a))
    return sum(0 in r and 1 not in r for r in rows) / len(rows)
