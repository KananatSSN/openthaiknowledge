"""ข้อ 18 — The five cubes of one print and one cube on top.

``check`` looks for the fewest cubes whose six outer faces give the prints; p lists the prints."""
from itertools import combinations, permutations

PARAMS = {'p': ('X/X', 'X', 'X', 'XX./XXX', 'XX', 'XXX/.X.')}
ANSWER = 6
VARIANTS = [{'p': ('XX/X.', 'X', 'XX/X.', 'X', 'XX/X.', 'X')}]


def solve(p=('X/X', 'X', 'X', 'XX./XXX', 'XX', 'XXX/.X.')):
    size = [sum(c == 'X' for c in t) for t in p]
    # with two layers in two directions two pairs of opposite prints each hold all the cubes
    n = max(size) + 1
    while not any(size[a] + size[b] == n == size[c] + size[d] for a, b, c, d in permutations(range(6), 4)):
        n += 1
    return n


def check(p=('X/X', 'X', 'X', 'XX./XXX', 'XX', 'XXX/.X.')):
    def norm(cells):
        out = []
        for turn in range(8):
            cells = {(y, -x) for x, y in cells}
            if turn == 4:
                cells = {(-x, y) for x, y in cells}
            a, b = min(x for x, y in cells), min(y for x, y in cells)
            out.append(tuple(sorted((x - a, y - b) for x, y in cells)))
        return min(out)
    want = sorted(norm({(x, y) for y, row in enumerate(t.split('/')) for x, c in enumerate(row) if c == 'X'}) for t in p)
    grid = [(x, y, z) for x in range(3) for y in range(2) for z in range(2)]
    def face(s, axis, pick):
        edge = pick(c[axis] for c in s)
        return norm({tuple(c[i] for i in range(3) if i != axis) for c in s if c[axis] == edge})
    for n in range(1, 13):
        for s in combinations(grid, n):
            if sorted(face(s, axis, pick) for axis in range(3) for pick in (min, max)) == want:
                return n
    return None

