"""ข้อ 29 — Four upright aisles, and one camera sees only one of them.

``check`` tries sets of crossings; n is the number of upright aisles."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 4
VARIANTS = [{'n': 5}]


def solve(n=4):
    level = 3
    return max(n, level)


def check(n=4):
    spots = [(x, y) for x in range(n) for y in (0, 2)] + [(1, 1), (2, 1)]
    for k in range(1, 9):
        for t in combinations(spots, k):
            if len({x for x, _ in t}) == n and len({y for _, y in t}) == 3:
                return k
    return None

