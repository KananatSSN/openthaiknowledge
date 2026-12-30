"""ข้อ 21 — 337 + 267 + 273.

``check`` marks all sums that can be reached; c is the free space."""
from itertools import combinations

PARAMS = {'c': 879}
ANSWER = 877
VARIANTS = [{'c': 870}]


def solve(c=879):
    files = (235, 337, 267, 327, 318, 273)
    return max(sum(t) for k in range(7) for t in combinations(files, k) if sum(t) <= c)


def check(c=879):
    reach = {0}
    for f in (235, 337, 267, 327, 318, 273):
        reach |= {v + f for v in reach}
    return next(v for v in range(c, -1, -1) if v in reach)

