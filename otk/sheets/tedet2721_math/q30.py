"""ข้อ 30 — 21 triangles stand on BC, so 15 on CD.

``check`` names the points on both sides; n is the number of triangles."""
from itertools import combinations

PARAMS = {'n': 36}
ANSWER = 10
VARIANTS = [{'n': 31}]


def solve(n=36):
    k = 2
    while k * (k - 1) // 2 < n - 21:
        k += 1
    return 6 + k - 2 if 21 + k * (k - 1) // 2 == n else None


def check(n=36):
    for last in range(6, 50):
        low = ['B', *range(1, 7)]
        side = [6, *range(7, last + 1), 'D']
        if len(list(combinations(low, 2))) + len(list(combinations(side, 2))) == n:
            return last
