"""ข้อ 17 — 9 + 3 + 1 upright and turned, and 2 tilted ones: 15.

``check`` tests all triples of points; n is the number of rows."""
from itertools import combinations

PARAMS = {'n': 4}
ANSWER = 15
VARIANTS = [{'n': 5}]


def solve(n=4):
    # every upright triangle of side s holds s equilateral triangles with the corners on its sides
    return sum(s * (n - s) * (n - s + 1) // 2 for s in range(1, n))


def check(n=4):
    p = [(2 * c - r, r) for r in range(n) for c in range(r + 1)]

    def d(a, b):
        return (a[0] - b[0]) ** 2 + 3 * (a[1] - b[1]) ** 2
    return sum(d(a, b) == d(b, c) == d(a, c) for a, b, c in combinations(p, 3))

