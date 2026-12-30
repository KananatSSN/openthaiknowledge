"""ข้อ 9 — Eight triangles: 24/2 = 12 edges and 12 − 8 + 2 = 6 corners.

``check`` glues the triangles as an octahedron and counts; t is the number of triangles, 8 or 4."""
from itertools import combinations

PARAMS = {'t': 8}
ANSWER = 18
VARIANTS = [{'t': 4}]


def solve(t=8):
    e = 3 * t // 2
    return e + e - t + 2


def check(t=8):
    solid = {8: [(i, j, k) for i in (0, 5) for j in (1, 4) for k in (2, 3)], 4: list(combinations(range(4), 3))}[t]
    edges = {pair for f in solid for pair in combinations(f, 2)}
    assert all(sum(set(e) <= set(f) for f in solid) == 2 for e in edges)
    return len(edges) + len({v for f in solid for v in f})

