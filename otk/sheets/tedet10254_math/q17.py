"""ข้อ 17 — 2413, 4123, 3214 and 1342 are the rows.

``check`` puts in the numbers one after the other; g lists the four given numbers with their places."""
from itertools import permutations, product

PARAMS = {'g': ((0, 0, 2), (1, 1, 1), (2, 3, 4), (3, 2, 4))}
ANSWER = 433
VARIANTS = [{'g': ((0, 0, 3), (1, 1, 1), (2, 3, 4), (3, 2, 4))}]


def solve(g=((0, 0, 2), (1, 1, 1), (2, 3, 4), (3, 2, 4))):
    parts = ('1224', '1124', '1324', '3334')
    good = set()
    for rows in product(permutations((1, 2, 3, 4)), repeat=4):
        if any(rows[r][c] != v for r, c, v in g) or any(len(set(x)) < 4 for x in zip(*rows)):
            continue
        if all(len({rows[r][c] for r in range(4) for c in range(4) if parts[r][c] == k}) == 4 for k in '1234'):
            good.add(100 * rows[0][1] + 10 * rows[3][1] + rows[1][3])
    assert len(good) == 1
    return good.pop()


def check(g=((0, 0, 2), (1, 1, 1), (2, 3, 4), (3, 2, 4))):
    parts = {'a': ((0, 0), (1, 0), (1, 1), (2, 0)), 'b': ((0, 1), (0, 2), (1, 2), (2, 2)), 'c': ((2, 1), (3, 0), (3, 1), (3, 2)), 'd': ((0, 3), (1, 3), (2, 3), (3, 3))}
    linked = {}
    for r in range(4):
        for c in range(4):
            near = {(r, k) for k in range(4)} | {(k, c) for k in range(4)}
            for cells in parts.values():
                if (r, c) in cells:
                    near |= set(cells)
            linked[r, c] = near - {(r, c)}
    found = []


    def fill(table):
        empty = [p for p in linked if p not in table]
        if not empty:
            found.append(int(f'{table[0, 1]}{table[3, 1]}{table[1, 3]}'))
            return
        options = {p: {1, 2, 3, 4} - {table.get(r) for r in linked[p]} for p in empty}
        p = min(empty, key=lambda t: len(options[t]))
        for v in options[p]:
            fill({**table, p: v})


    fill({(r, c): v for r, c, v in g})
    return found[0] if len(set(found)) == 1 else None

