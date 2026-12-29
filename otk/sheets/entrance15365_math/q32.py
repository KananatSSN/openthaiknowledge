"""ข้อ 32 — C(10, 3) − C(4, 3).

``check`` places the points and leaves out the flat triples."""
from itertools import combinations
from math import comb

PARAMS = {'n': 10, 'line': 4}
ANSWER = 116
VARIANTS = [{'line': 5}, {'n': 8}]


def solve(n=10, line=4):
    return comb(n, 3) - comb(line, 3)


def check(n=10, line=4):
    # points on a steep parabola have no three in line, with each other or with the points on y = 0
    pts = [(i, 0) for i in range(line)] + [(100 + 7 * k, (100 + 7 * k) ** 2) for k in range(n - line)]
    return sum((b[0] - a[0]) * (c[1] - a[1]) != (c[0] - a[0]) * (b[1] - a[1]) for a, b, c in combinations(pts, 3))
