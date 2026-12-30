"""ข้อ 11 — One triangle for each corner cut off.

``check`` tries all three corners of the cube; d is the square of the side of the triangle."""
from itertools import combinations, product

PARAMS = {'d': 2}
ANSWER = 8
VARIANTS = [{'d': 1}]


def solve(d=2):
    # the three neighbours of a corner make one triangle
    n = 0
    for corner in range(8):
        ends = [corner ^ bit for bit in (1, 2, 4)]
        n += all((p ^ q).bit_count() == d for p, q in combinations(ends, 2))
    return n


def check(d=2):
    V = list(product((0, 1), repeat=3))
    dist = lambda p, q: sum((a - b) ** 2 for a, b in zip(p, q))
    return sum(dist(p, q) == dist(q, r) == dist(p, r) == d for p, q, r in combinations(V, 3))

