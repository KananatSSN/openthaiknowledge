"""ข้อ 20 — Colouring the cells one after the other under the conditions gives 96.

``check`` tests every colouring; rows are the lengths of the rows."""
from itertools import product

PARAMS = {'rows': (2, 3, 4)}
ANSWER = 96
VARIANTS = [{'rows': (2, 3)}]


def solve(rows=(2, 3, 4)):
    cells = [(r, c) for r, n in enumerate(rows) for c in range(n)]

    def go(i, col):
        if i == len(cells):
            return 1
        r, c = cells[i]
        total = 0
        for k in range(3):
            if k in (col.get((r - 1, c)), col.get((r, c - 1))):
                continue
            box = [col.get(p) for p in ((r - 1, c - 1), (r - 1, c), (r, c - 1))]
            if None not in box and len({k, *box}) < 3:
                continue
            total += go(i + 1, {**col, (r, c): k})
        return total
    return go(0, {})


def check(rows=(2, 3, 4)):
    cells = [(r, c) for r, n in enumerate(rows) for c in range(n)]
    n = 0
    for t in product(range(3), repeat=len(cells)):
        col = dict(zip(cells, t))
        ok = all(col[r, c] != col.get((r + 1, c)) and col[r, c] != col.get((r, c + 1)) for r, c in cells)
        for r, c in cells:
            box = [(r, c), (r, c + 1), (r + 1, c), (r + 1, c + 1)]
            if ok and all(p in col for p in box):
                ok = len({col[p] for p in box}) == 3
        n += ok
    return n

