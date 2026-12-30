"""ข้อ 26 — Two nets at the left and one at the right.

``check`` rolls a die over the wall; g lists the rows, . for a missing or empty square."""
from itertools import product

PARAMS = {'g': ('61...2..', '23.41463', '565.25.1', '.4433662')}
ANSWER = 3
VARIANTS = [{'g': ('6....2..', '23.41463', '565.25.1', '.4433662')}]


def solve(g=('61...2..', '23.41463', '565.25.1', '.4433662')):
    cell = {(r, c): int(x) for r, row in enumerate(g) for c, x in enumerate(row) if x != '.'}
    near = lambda r, c: ((r, c + 1), (r + 1, c), (r, c - 1), (r - 1, c))
    group = {frozenset([p]) for p in cell}
    for _ in range(5):
        group = {s | {t} for s in group for p in s for t in near(*p) if t in cell and t not in s and cell[t] not in {cell[x] for x in s}}
    count = 0
    for s in group:
        face = {}
        todo = [(min(s), (0, 0, -1), (1, 0, 0), (0, 1, 0))]          # square, its outward direction, right and down on it
        while todo:
            p, out, right, down = todo.pop()
            face[p] = out
            back = tuple(-x for x in out)
            for t, new in zip(near(*p), ((right, back, down), (down, right, back), (tuple(-x for x in right), out, down), (tuple(-x for x in down), right, out))):
                if t in s and t not in face:
                    todo.append((t, *new))
        side = {out: cell[p] for p, out in face.items()}
        count += len(side) == 6 and all(v + side[tuple(-x for x in out)] == 7 for out, v in side.items())
    return count


def check(g=('61...2..', '23.41463', '565.25.1', '.4433662')):
    cell = {(r, c): int(x) for r, row in enumerate(g) for c, x in enumerate(row) if x != '.'}
    nets = set()
    for p, v in cell.items():
        for north, east in product(range(1, 7), repeat=2):
            if len({min(x, 7 - x) for x in (v, north, east)}) < 3:
                continue
            rolls = {frozenset([(p, v, north, east)])}               # square, bottom, north and east side of the die
            for _ in range(5):
                new = set()
                for s in rolls:
                    used = {x[1] for x in s}
                    for (r, c), b, n, e in s:
                        for q, die in (((r, c + 1), (e, n, 7 - b)), ((r, c - 1), (7 - e, n, b)), ((r - 1, c), (n, 7 - b, e)), ((r + 1, c), (7 - n, b, e))):
                            if cell.get(q) == die[0] and die[0] not in used:
                                new.add(s | {(q, *die)})
                rolls = new
            nets |= {frozenset(x[0] for x in s) for s in rolls}
    return len(nets)

