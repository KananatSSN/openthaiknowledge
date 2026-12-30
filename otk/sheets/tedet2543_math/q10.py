"""ข้อ 10 — 12 old edges and 3 new ones at each of the 8 corners.

``check`` builds the solid from its corner points; s is the solid."""
from itertools import combinations, product

PARAMS = {'s': 'cube'}
ANSWER = 36
VARIANTS = [{'s': 'tetrahedron'}]


def solve(s='cube'):
    corners, at = {'cube': (8, 3), 'tetrahedron': (4, 3)}[s]
    old = corners * at // 2
    return old + corners * at


def check(s='cube'):
    cube = list(product((0, 1), repeat=3))
    p = cube if s == 'cube' else [c for c in cube if sum(c) % 2 == 0]
    d = min(sum((x - y) ** 2 for x, y in zip(a, b)) for a, b in combinations(p, 2))
    near = {a: [b for b in p if sum((x - y) ** 2 for x, y in zip(a, b)) == d] for a in p}
    # new corner points sit on the old edges; join them along an old edge or around an old corner
    q = [(a, b) for a in p for b in near[a]]
    return sum((a, b) == (d2, c) or a == c for (a, b), (c, d2) in combinations(q, 2))

