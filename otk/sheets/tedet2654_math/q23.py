"""ข้อ 23 — 56 − 4.

``check`` tests all triples of points; p lists the points between the corners."""
from itertools import combinations

PARAMS = {'p': ((1, 0), (2, 1), (1, 2), (0, 1))}
ANSWER = 52
VARIANTS = [{'p': ((1, 0), (2, 1), (1, 2))}]


def solve(p=((1, 0), (2, 1), (1, 2), (0, 1))):
    n = 4 + len(p)
    return n * (n - 1) * (n - 2) // 6 - len(p)


def check(p=((1, 0), (2, 1), (1, 2), (0, 1))):
    points = ((0, 0), (2, 0), (2, 2), (0, 2)) + p
    return sum((b[0] - a[0]) * (c[1] - a[1]) != (b[1] - a[1]) * (c[0] - a[0]) for a, b, c in combinations(points, 3))

