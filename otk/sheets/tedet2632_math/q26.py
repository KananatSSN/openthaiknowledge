"""ข้อ 26 — Only the corner shape 3 + 3 and the shape with four arms cannot be built.

``check`` takes away every pair of neighbours; s is the last of the eight solids."""
from itertools import combinations

PARAMS = {'s': ((0, -1, 0), (0, 0, 0), (1, 0, 0), (2, 0, 0), (2, 0, 1))}
ANSWER = 6
VARIANTS = [{'s': ((0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (4, 0, 0))}]


def solve(s=((0, -1, 0), (0, 0, 0), (1, 0, 0), (2, 0, 0), (2, 0, 1))):
    solids = (((0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (1, 1, 0)), ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1), (0, 0, 2)),
              ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, -1, 0), (0, 0, 1)), ((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 2)),
              ((0, 2, 0), (1, 2, 0), (1, 1, 0), (1, 0, 0), (2, 0, 0)), ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1), (2, 0, 1)),
              ((0, 0, 0), (1, 0, 0), (2, 0, 0), (1, -1, 0), (1, 0, 1)), s)
    d2 = lambda a, b: sum((x - y) ** 2 for x, y in zip(a, b))
    n = 0
    for w in solids:
        # the corner piece has the squared distances 1, 1 and 2
        n += any(sorted(d2(a, b) for a, b in combinations(t, 2)) == [1, 1, 2] and d2(*[c for c in w if c not in t]) == 1 for t in combinations(w, 3))
    return n


def check(s=((0, -1, 0), (0, 0, 0), (1, 0, 0), (2, 0, 0), (2, 0, 1))):
    solids = (((0, 0, 0), (1, 0, 0), (2, 0, 0), (3, 0, 0), (1, 1, 0)), ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1), (0, 0, 2)),
              ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, -1, 0), (0, 0, 1)), ((0, 0, 0), (1, 0, 0), (0, 0, 1), (1, 0, 1), (1, 0, 2)),
              ((0, 2, 0), (1, 2, 0), (1, 1, 0), (1, 0, 0), (2, 0, 0)), ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 0, 1), (2, 0, 1)),
              ((0, 0, 0), (1, 0, 0), (2, 0, 0), (1, -1, 0), (1, 0, 1)), s)
    unit = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1))
    step = lambda p, u: tuple(a + b for a, b in zip(p, u))
    n = 0
    for w in map(set, solids):
        ok = False
        for p in w:
            for u in unit:
                for v in unit:
                    if u != v and u != tuple(-t for t in v):
                        piece = {p, step(p, u), step(p, v)}
                        rest = w - piece
                        ok |= piece <= w and any(step(r, e) in rest for r in rest for e in unit)
        n += ok
    return n

