"""ข้อ 29 — C(20, 3) = 1140 less 84 triples on a line (40 in rows, 20 in columns, 24 slanted): 1056.

``check`` tests all triples; w is the number of columns."""
from itertools import combinations
from math import comb, gcd

PARAMS = {'w': 5}
ANSWER = 1056
VARIANTS = [{'w': 4}]


def solve(w=5):
    # a segment with steps (dx, dy) has gcd − 1 lattice points inside
    line = 0
    for dx in range(w):
        for dy in range(4):
            if dx or dy:
                places = (w - dx) * (4 - dy) * (2 if dx and dy else 1)
                line += places * (gcd(dx, dy) - 1)
    return comb(4 * w, 3) - line


def check(w=5):
    pts = [(x, y) for x in range(1, w + 1) for y in range(1, 5)]
    return sum((b[0] - a[0]) * (c[1] - a[1]) != (c[0] - a[0]) * (b[1] - a[1]) for a, b, c in combinations(pts, 3))
