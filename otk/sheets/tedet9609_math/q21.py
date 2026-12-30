"""ข้อ 21 — Block C has 18 − 7 − 4 = 7 cubes. The answer is the option number.

``check`` derives the hidden cube of B from its handedness; o lists the cubes of each option (right, back, up)."""
from itertools import permutations, product

PARAMS = {'o': [[(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (0, 2, 0), (1, 2, 0)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1), (0, 2, 0), (0, 2, 1), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 2, 0), (1, 1, 0), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 2, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, 1), (1, 2, 0), (2, 2, 0)]]}
ANSWER = 2
VARIANTS = [{'o': [[(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1), (0, 2, 0), (0, 2, 1), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 2, 0), (1, 1, 0), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 2, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, 1), (1, 2, 0), (2, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (0, 2, 0), (1, 2, 0)]]}]


def turns(cells):
    """All 24 positions of a block, moved to the corner."""
    out = set()
    for p in permutations(range(3)):
        for s in product((1, -1), repeat=3):
            sign = s[0] * s[1] * s[2] * (1 if p in ((0, 1, 2), (1, 2, 0), (2, 0, 1)) else -1)
            if sign == 1:
                new = [tuple(s[k] * c[p[k]] for k in range(3)) for c in cells]
                low = [min(c[k] for c in new) for k in range(3)]
                out.add(tuple(sorted(tuple(c[k] - low[k] for k in range(3)) for c in new)))
    return out


def solve(o=[[(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (0, 2, 0), (1, 2, 0)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1), (0, 2, 0), (0, 2, 1), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 2, 0), (1, 1, 0), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 2, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, 1), (1, 2, 0), (2, 2, 0)]]):
    box = set(product(range(3), range(3), range(2)))
    a = {(x, 0, z) for x in range(3) for z in range(2)} | {(2, 1, 1)}
    light = {(0, 1, 1), (1, 1, 1), (0, 2, 1)}
    wall = [(0, y, z) for y in range(3) for z in range(2)] + [(1, 2, 0)]
    assert tuple(sorted(a)) in turns(wall)
    block = turns([(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1)])
    rest = set()
    for b in block:
        for dx, dy, dz in box:
            put = {(x + dx, y + dy, z + dz) for x, y, z in b}
            if put <= box - a and {c for c in put if c[2] == 1} == light:
                rest.add(tuple(sorted(box - a - put)))
    assert len(rest) == 1
    same = turns(rest.pop())
    return next(k for k, c in enumerate(o, 1) if tuple(sorted(tuple(x) for x in c)) in same)


def check(o=[[(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (0, 2, 0), (1, 2, 0)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 1, 1), (0, 2, 0), (0, 2, 1), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 2, 0), (1, 1, 0), (1, 2, 0)], [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0), (1, 2, 1)], [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 2, 0), (0, 2, 1), (1, 2, 0), (2, 2, 0)]]):
    # C: the row at the back with both ends coming forward, and two cubes on the middle and the right end
    c = [(0, 0, 0), (0, -1, 0), (1, 0, 0), (2, 0, 0), (2, -1, 0), (1, 0, 1), (2, 0, 1)]


    def mark(cells):
        # distances, and the signed volumes from the centre, which tell a block from its mirror image
        n = len(cells)
        centre = [sum(p[k] for p in cells) for k in range(3)]
        v = [tuple(n * p[k] - centre[k] for k in range(3)) for p in cells]
        far = sorted(sum((s - t) ** 2 for s, t in zip(p, r)) for p in v for r in v)
        size = [sum(t * t for t in p) for p in v]
        vol = 0
        for i, p in enumerate(v):
            for j, r in enumerate(v):
                for k, s in enumerate(v):
                    d = p[0] * (r[1] * s[2] - r[2] * s[1]) - p[1] * (r[0] * s[2] - r[2] * s[0]) + p[2] * (r[0] * s[1] - r[1] * s[0])
                    vol += d * size[i] * size[j] ** 2 * size[k] ** 3
        return far, vol


    assert mark(c)[1] != 0
    return next(k for k, x in enumerate(o, 1) if mark(x) == mark(c))

