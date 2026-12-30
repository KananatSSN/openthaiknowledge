"""ข้อ 29 — A, C, D, E, H and I.

``check`` fits the faces one after another; p lists the faces row by row."""
from itertools import product

PARAMS = {'p': ('010101010', '100100000', '101000101', '100000001', '100000010', '110000010', '100000100', '010010000', '010001000', '010000010', '000111000')}
ANSWER = 6
VARIANTS = [{'p': ('010101010', '100100000', '101000101', '100000001', '110000010', '100000100', '010010000', '010000010', '000111000')}]


def face(axis, side):
    cells = []
    for a, b in product(range(3), repeat=2):
        c = [a, b]
        c.insert(axis, side)
        cells.append(tuple(c))
    return cells


FACES = [face(axis, side) for axis in range(3) for side in (0, 2)]


def turned(x):
    rows, out = [x[:3], x[3:6], x[6:]], set()
    for _ in range(4):
        rows = [''.join(r) for r in zip(*rows[::-1])]
        out |= {''.join(rows), ''.join(r[::-1] for r in rows)}
    return sorted(out)


def solve(p=('010101010', '100100000', '101000101', '100000001', '100000010', '110000010', '100000100', '010010000', '010001000', '010000010', '000111000')):
    def fits(colour, k, views):
        if k == 6:
            return True
        for v in views:
            new = dict(zip(FACES[k], v))
            if all(colour.get(c, x) == x for c, x in new.items()) and fits({**colour, **new}, k + 1, views):
                return True
        return False


    return sum(fits({}, 0, turned(x)) for x in p)


def check(p=('010101010', '100100000', '101000101', '100000001', '100000010', '110000010', '100000100', '010010000', '010001000', '010000010', '000111000')):
    # the corners of the cube decide the corners of the faces, the edges the rest
    count = 0
    corner = list(product((0, 2), repeat=3))
    for x in p:
        views = turned(x)
        good = False
        for dark in product('01', repeat=8):
            at = dict(zip(corner, dark))
            ways = [[v for v in views if all(at[c] == y for c, y in zip(f, v) if c in at)] for f in FACES]
            if all(ways) and not good:
                for a, b in product(ways[0], ways[1]):          # two opposite faces
                    fixed = {**dict(zip(FACES[0], a)), **dict(zip(FACES[1], b))}
                    rest = [[v for v in w if all(fixed.get(c, y) == y for c, y in zip(f, v))] for f, w in zip(FACES[2:], ways[2:])]
                    for choice in product(*rest):
                        seen = {}
                        for f, v in zip(FACES[2:], choice):
                            for c, y in zip(f, v):
                                seen.setdefault(c, set()).add(y)
                        good = good or all(len(s) == 1 for s in seen.values())
        count += good
    return count

