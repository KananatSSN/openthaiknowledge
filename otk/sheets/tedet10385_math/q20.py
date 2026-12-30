"""ข้อ 20 — 16 rectangles and 6 trapezia with a side on the diagonal line.

``check`` tests all quadrilaterals between grid points whose sides lie on drawn lines; d is 1 when the diagonal is drawn."""
from itertools import permutations

PARAMS = {'d': 1}
ANSWER = 22
VARIANTS = [{'d': 0}]


def solve(d=1):
    return 2 * 2 * 2 * 2 + 6 * d


def check(d=1):
    pts = [(x, y) for x in range(4) for y in range(4)]
    def drawn(p, q):
        return p[0] == q[0] or p[1] == q[1] or (d and p[0] + p[1] == 4 and q[0] + q[1] == 4)
    def turn(a, b, c):
        return (b[0] - a[0]) * (c[1] - b[1]) - (b[1] - a[1]) * (c[0] - b[0])
    n = 0
    for a, b, c, e in permutations(pts, 4):
        if a == min(a, b, c, e) and drawn(a, b) and drawn(b, c) and drawn(c, e) and drawn(e, a):
            ring = (a, b, c, e)
            if all(turn(ring[k], ring[(k + 1) % 4], ring[(k + 2) % 4]) > 0 for k in range(4)):
                star = (1.5, 1.5)
                n += all(turn(ring[k], ring[(k + 1) % 4], star) > 0 for k in range(4))
    return n

