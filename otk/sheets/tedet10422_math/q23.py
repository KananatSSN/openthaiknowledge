"""ข้อ 23 — Along an edge, along a face and through the middle.

``check`` turns the cube; n is the number of black cubes."""
from itertools import combinations, permutations, product

PARAMS = {'n': 2}
ANSWER = 3
VARIANTS = [{'n': 4}]


def solve(n=2):
    corners = list(product((-1, 1), repeat=3))
    moves = []
    for p in permutations(range(3)):
        even = p in ((0, 1, 2), (1, 2, 0), (2, 0, 1))
        for s in corners:
            if (s[0] * s[1] * s[2] == 1) == even:
                moves.append((p, s))
    assert len(moves) == 24
    kinds = set()
    for black in combinations(corners, n):
        kinds.add(min(tuple(sorted(tuple(s[i] * c[p[i]] for i in range(3)) for c in black)) for p, s in moves))
    return len(kinds)


def check(n=2):
    # Burnside: rotations of a cube by the cycles of the corners
    def ways(cycles):
        row = [1] + [0] * 8
        for c in cycles:
            row = [x + (row[k - c] if k >= c else 0) for k, x in enumerate(row)]
        return row[n]


    return (ways([1] * 8) + 6 * ways([4, 4]) + 3 * ways([2] * 4) + 6 * ways([2] * 4) + 8 * ways([1, 1, 3, 3])) // 24

