"""ข้อ 2.4 — every triangle has G and two of the six points on the line: C(6, 2) = 15.

The answer is the count. ``check`` tests every triple of points for collinearity."""

PARAMS = {'n': 6}
ANSWER = 15
VARIANTS = [{'n': 5}, {'n': 8}, {'n': 3}]


def solve(n=6):
    return n * (n - 1) // 2


def check(n=6):
    from itertools import combinations
    pts = [(i, i) for i in range(n)] + [(0, 5)]
    col = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) == (q[1] - p[1]) * (r[0] - p[0])
    return sum(1 for a, b, c in combinations(pts, 3) if not col(a, b, c))
