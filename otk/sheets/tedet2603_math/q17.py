"""ข้อ 17 — All nets but the fourth fold to the regular octahedron. The answer is the option number.

``check`` folds the triangles in space with the dihedral angle of the octahedron; nets lists, row by row, the half steps at which the triangles start."""
from math import acos, cos, pi, sin, sqrt

PARAMS = {'nets': (('0', '012345', '1'), ('0', '012345', '5'), ('', '0123', '3456'), ('', '3', '01234', '45'), ('0', '0123', '345'))}
ANSWER = 4
VARIANTS = [{'nets': (('', '3', '01234', '45'), ('0', '012345', '5'), ('', '0123', '3456'), ('0', '012345', '1'), ('0', '0123', '345'))}]


def triangles(net):
    """The corners (half steps, line) of every triangle, all in the same sense of rotation."""
    out = []
    for r, row in enumerate(net):
        for c in map(int, row):
            up = (r + c) % 2 == 0
            out.append(((c, -r - 1), (c + 2, -r - 1), (c + 1, -r)) if up else ((c + 2, -r), (c, -r), (c + 1, -r - 1)))
    return out


def solve(nets=(('0', '012345', '1'), ('0', '012345', '5'), ('', '0123', '3456'), ('', '3', '01234', '45'), ('0', '0123', '345'))):
    # the corners of an octahedron are +-1, +-2, +-3; the next triangle replaces a corner by the opposite one
    out = []
    for net in nets:
        cells = triangles(net)
        label = {cells[0]: dict(zip(cells[0], (1, 2, 3)))}
        todo = [cells[0]]
        while todo:
            t = todo.pop()
            for u in cells:
                both = [p for p in u if p in t]
                if u not in label and len(both) == 2:
                    old, = (p for p in t if p not in u)
                    new, = (p for p in u if p not in t)
                    label[u] = {**{p: label[t][p] for p in both}, new: -label[t][old]}
                    todo.append(u)
        out.append(len({frozenset(v.values()) for v in label.values()}) == 8)
    return out.index(False) + 1 if out.count(False) == 1 else None


def check(nets=(('0', '012345', '1'), ('0', '012345', '5'), ('', '0123', '3456'), ('', '3', '01234', '45'), ('0', '0123', '345'))):
    turn = pi - acos(-1 / 3)
    odd = []
    for k, net in enumerate(nets, 1):
        cells = triangles(net)
        place = {cells[0]: [(p[0] / 2, p[1] * sqrt(3) / 2, 0.0) for p in cells[0]]}
        todo = [cells[0]]
        while todo:
            t = todo.pop()
            for u in cells:
                both = [p for p in u if p in t]
                if u in place or len(both) != 2:
                    continue
                at = dict(zip(t, place[t]))
                old, = (p for p in t if p not in u)
                mid = [(x + y) / 2 for x, y in zip(at[both[0]], at[both[1]])]
                out = [m - x for m, x in zip(mid, at[old])]
                i = t.index(old)
                a, b, c = at[old], at[t[(i + 1) % 3]], at[t[(i + 2) % 3]]
                v, w = [y - x for x, y in zip(a, b)], [y - x for x, y in zip(a, c)]
                up = [v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0]]   # length sqrt(3)/2
                new = tuple(m + cos(turn) * x + sin(turn) * y for m, x, y in zip(mid, out, up))
                place[u] = [at[p] if p in at else new for p in u]
                todo.append(u)
        spots = {tuple(round(sum(p[j] for p in v), 6) + 0.0 for j in range(3)) for v in place.values()}
        if len(spots) < 8:
            odd.append(k)
    return odd[0] if len(odd) == 1 else None

