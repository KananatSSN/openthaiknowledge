"""ข้อ 24 — Two of the 5 points and the single point: 10.

``check`` tests all triples with coordinates; n is the 5."""
from itertools import combinations

PARAMS = {'n': 5}
ANSWER = 10
VARIANTS = [{'n': 6}]


def solve(n=5):
    return n * (n - 1) // 2


def check(n=5):
    pts = [(k, 0) for k in range(n)] + [(2, 1)]
    return sum((b[0] - a[0]) * (c[1] - a[1]) != (b[1] - a[1]) * (c[0] - a[0]) for a, b, c in combinations(pts, 3))

