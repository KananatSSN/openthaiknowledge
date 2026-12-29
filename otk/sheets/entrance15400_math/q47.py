"""ข้อ 47 — Two of the other 11 points: C(11, 2) = 55.

``check`` lists the triangles."""
from itertools import combinations

PARAMS = {'n': 12}
ANSWER = 55
VARIANTS = [{'n': 10}]


def solve(n=12):
    return (n - 1) * (n - 2) // 2


def check(n=12):
    return sum(0 in t for t in combinations(range(n), 3))
