"""ข้อ 3 — 4 points in A; in B the centre and 6 points of the circle.

``check`` finds the centres of the petal arcs from their ends; a lists the centres of the arcs in A."""
PARAMS = {'a': [(0, 0), (-1, 1), (1, 1), (1, 1), (1, 1), (1, -1)]}
ANSWER = 11
VARIANTS = [{'a': [(0, 0), (-1, 1), (1, 1), (1, 1), (1, 1)]}]


def solve(a=[(0, 0), (-1, 1), (1, 1), (1, 1), (1, 1), (1, -1)]):
    petals = set()
    for p in (30, 150, 210, 330):
        petals |= {(p + 60) % 360, (p - 60) % 360}
    return len(set(map(tuple, a))) + len(petals) + 1


def check(a=[(0, 0), (-1, 1), (1, 1), (1, 1), (1, 1), (1, -1)]):
    # unit circle in the basis 1, w of the triangular lattice, turned by 30 degrees
    ring = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
    tips = [ring[0], ring[2], ring[3], ring[5]]
    near = lambda p, q: (p[0] - q[0], p[1] - q[1]) in ring
    centres = {(0, 0)} | {m for m in ring for t in tips if near(m, t)}
    return len(centres) + sum(a[i] not in a[:i] for i in range(len(a)))

