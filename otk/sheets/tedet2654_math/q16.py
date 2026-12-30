"""ข้อ 16 — 44 triangles.

``check`` tests all triples of points; d is the number of slanted lines in a square."""
from itertools import combinations

PARAMS = {'d': 2}
ANSWER = 44
VARIANTS = [{'d': 1}]


def solve(d=2):
    # by size, in quarters of a small square: 16 of 1, 16 of 2, 8 of 4 and 4 of 8
    return 16 + 16 + 8 + 4 if d == 2 else 8 + 2


def check(d=2):
    lines = [('x', 0), ('x', 2), ('x', 4), ('y', 0), ('y', 2), ('y', 4), ('u', 0), ('v', 4)]
    lines += [('u', 2), ('u', -2), ('v', 2), ('v', 6)]           # u: x - y, v: x + y
    if d == 1:
        lines = [t for t in lines if t[0] != 'v']
    form = {'x': (1, 0), 'y': (0, 1), 'u': (1, -1), 'v': (1, 1)}
    count = 0
    for t in combinations(lines, 3):
        if len({k for k, _ in t}) < 3:
            continue
        points = set()
        for (k, c), (m, e) in combinations(t, 2):
            (a, b), (f, g) = form[k], form[m]
            det = a * g - b * f
            points.add(((c * g - b * e) / det, (a * e - c * f) / det))
        count += len(points) == 3 and all(0 <= x <= 4 and 0 <= y <= 4 for x, y in points)
    return count

