"""ข้อ 28 — Three neighbours can start at each of the six triangles.

``check`` tries all choices of triangles; n is the 3 triangles."""
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 6
VARIANTS = [{'n': 6}]


def solve(n=3):
    return 6 if n < 6 else 1


def check(n=3):
    found = set()
    for t in combinations(range(6), n):
        joined = sum((k + 1) % 6 in t for k in t)
        if joined >= n - 1:
            found.add(t)
    return len(found)

