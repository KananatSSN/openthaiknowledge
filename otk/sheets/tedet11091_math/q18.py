"""ข้อ 18 — Three directions with 4 edges each.

``check`` compares the edges as vectors; n is the number of sides of the base."""
from itertools import combinations
from math import comb, cos, pi, sin

PARAMS = {'n': 4}
ANSWER = 18
VARIANTS = [{'n': 6}]


def solve(n=4):
    # the edges of the base come in parallel pairs, and the base twice
    assert n % 2 == 0
    return n // 2 * comb(4, 2) + comb(n, 2)


def check(n=4):
    corner = [(round(cos(2 * pi * k / n), 9), round(sin(2 * pi * k / n), 9)) for k in range(n)]
    edges = [(0, 0, 1)] * n
    for k in range(n):
        a, b = corner[k], corner[(k + 1) % n]
        edges += [(b[0] - a[0], b[1] - a[1], 0)] * 2
    count = 0
    for a, b in combinations(edges, 2):
        cross = (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])
        count += all(abs(t) < 1e-6 for t in cross)
    return count

