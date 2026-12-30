"""ข้อ 19 — 9 rectangles, 4 trapezoids and 2 triangles.

``check`` joins the regions and counts the corners; t is the 2 triangles at the sides."""
from itertools import combinations

PARAMS = {'t': 2}
ANSWER = 15
VARIANTS = [{'t': 1}]


def corners(parts):
    # the corners of the union of some regions, None if its border is not one simple loop
    edges = {(p[i - 1], p[i]) for p in parts for i in range(len(p))}
    edges = {(a, b) for a, b in edges if (b, a) not in edges}
    after = dict(edges)
    if len(after) != len(edges):
        return None
    loop = [min(after)]
    while after[loop[-1]] != loop[0]:
        loop.append(after[loop[-1]])
    if len(loop) != len(edges):
        return None
    turn = lambda a, b, c: (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
    return sum(turn(loop[i - 2], loop[i - 1], loop[i]) != 0 for i in range(len(loop)))


def solve(t=2):
    return 9 + 2 * t + t


def check(t=2):
    square = lambda x, y: ((x, y), (x + 1, y), (x + 1, y + 1), (x, y + 1))
    regions = [square(0, 0), square(1, 0), square(0, 1), square(1, 1), ((-1, 1), (0, 1), (0, 2)), ((2, 0), (3, 1), (2, 1))][:4 + t]
    return sum(corners(s) in (3, 4) for k in range(1, 7) for s in combinations(regions, k))

