"""ข้อ 28 — 8 triangles and 9 quadrilaterals.

``check`` joins the regions of the star and counts the corners; k is the 6 points of the star."""
from itertools import combinations

PARAMS = {'k': 6}
ANSWER = 72
VARIANTS = [{'k': 5}]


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


def solve(k=6):
    pts = range(k)
    triangles = k + ({0, 2, 4} <= set(pts)) + ({1, 3, 5} <= set(pts))
    # the middle with two opposite points is a rhombus, with two points two places apart a trapezoid
    quads = sum((a - b) % 6 in (2, 3, 4) for a in pts for b in range(a))
    return triangles * quads


def check(k=6):
    ring = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]   # slanted coordinates of the hexagon
    tips = [(ring[i], (ring[i][0] + ring[(i + 1) % 6][0], ring[i][1] + ring[(i + 1) % 6][1]), ring[(i + 1) % 6]) for i in range(k)]
    regions = [tuple(ring)] + tips
    found = [corners(s) for n in range(1, k + 2) for s in combinations(regions, n)]
    return found.count(3) * found.count(4)

