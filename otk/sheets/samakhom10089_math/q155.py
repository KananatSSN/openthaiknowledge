"""ข้อ 155 — Of 56 triangles 32 share one side with the octagon and 8 share two: 16/56 = 2/7.

``check`` lists the triangles; n is the number of sides."""
from itertools import combinations
from math import comb

PARAMS = {'n': 8}
ANSWER = 2 / 7
VARIANTS = [{'n': 10}]


def solve(n=8):
    return (comb(n, 3) - n * (n - 4) - n) / comb(n, 3)


def check(n=8):
    rows = list(combinations(range(n), 3))
    return sum(all((b - a) % n not in (1, n - 1) for a, b in combinations(t, 2)) for t in rows) / len(rows)
