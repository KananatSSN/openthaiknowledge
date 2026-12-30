"""ข้อ 9 — Three triangular prisms with 5 faces, 9 edges and 6 vertices each.

``check`` counts them for each prism; n is the number of pieces."""
from itertools import combinations

PARAMS = {'n': 3}
ANSWER = 60
VARIANTS = [{'n': 4}]


def solve(n=3):
    return n * (5 + 9 + 6)


def check(n=3):
    total = 0
    for _ in range(n):
        points = [(k, level) for k in range(3) for level in range(2)]
        edges = [(p, q) for p, q in combinations(points, 2) if p[0] == q[0] or p[1] == q[1]]
        faces = len(points) and 2 - len(points) + len(edges)          # Euler
        total += len(points) + len(edges) + faces
    return total

