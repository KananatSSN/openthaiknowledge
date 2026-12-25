"""ข้อ 9 — the centres 1 − 3i and 4 + i are 5 apart, and the radii take off 2: 3.

``z0`` and ``w0`` are the centres and ``r`` the two radii. ``check`` narrows the distance along the edges."""
import math

PARAMS = {'z0': (1, -3), 'w0': (4, 1), 'r': (1, 1)}
ANSWER = 3
VARIANTS = [{'w0': (6, 9)}, {'r': (2, 2.5)}, {'r': (3, 4)}]


def solve(z0, w0, r):
    return max(0, math.dist(z0, w0) - sum(r))


def check(z0, w0, r):
    # move each point in turn to the nearest one of its disc
    def nearest(p, centre, radius):
        d = math.dist(p, centre)
        return p if d <= radius else tuple(c + (v - c) * radius / d for v, c in zip(p, centre))
    z, w = z0, w0
    for _ in range(3000):
        z = nearest(w, z0, r[0])
        w = nearest(z, w0, r[1])
    return math.dist(z, w)
