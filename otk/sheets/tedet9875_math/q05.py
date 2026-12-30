"""ข้อ 5 — The right angles of the square do not fit with multiples of 60°. The answer is the option number.

``check`` covers a trapezium of triangles with every set that fits the triangle grid; o lists the sets."""
from itertools import product

PARAMS = {'o': ['AD', 'BE', 'DE', 'BCD', 'ABD']}
ANSWER = 4
VARIANTS = [{'o': ['BE', 'DE', 'BCD', 'ABD', 'AD']}]


def solve(o=['AD', 'BE', 'DE', 'BCD', 'ABD']):
    angles = {'A': [120], 'B': [60, 120], 'C': [90], 'D': [60], 'E': [60, 120]}
    return next(k for k, s in enumerate(o, 1) if any(a % 60 for x in s for a in angles[x]))


def check(o=['AD', 'BE', 'DE', 'BCD', 'ABD']):
    def near(t):
        r, i, down = t
        return [(r, i, 0), (r, i + 1, 0), (r + 1, i, 0)] if down else [(r, i, 1), (r, i - 1, 1), (r - 1, i, 1)]


    def pieces(name, t, free):
        if name == 'D':
            return [{t}]
        if name == 'E':
            return [{t, u} for u in near(t) if u in free]
        if name == 'B':
            chains = [{t, u, v} for u in near(t) if u in free for v in near(u) + near(t) if v in free]
            return [c for c in chains if len(c) == 3]
        out = []
        for r, i in product(range(4), range(6)):
            ring = {(r, i, 0), (r, i - 1, 1), (r, i - 1, 0), (r - 1, i - 1, 1), (r - 1, i, 0), (r - 1, i, 1)}
            if t in ring and ring <= free:
                out.append(ring)
        return out


    def cover(free, names, used):
        if not free:
            return used == set(names)
        t = min(free)
        return any(cover(free - p, names, used | {x}) for x in names for p in pieces(x, t, free))


    def works(names):
        if 'C' in names:
            return False
        for high, base in ((1, 2), (1, 3), (1, 4), (2, 3), (2, 4)):
            area = {(r, i, 0) for r in range(high) for i in range(base - r)} | {(r, i, 1) for r in range(high) for i in range(base - r - 1)}
            if cover(frozenset(area), names, set()):
                return True
        return False


    return next(k for k, s in enumerate(o, 1) if not works(s))

