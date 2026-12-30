"""ข้อ 25 — Counting the neighbours of the five black cubes without repetition gives 15.

``check`` tests each of the 36 cubes; black lists the black cubes seen from the front corner: left, right, up."""
from itertools import product

PARAMS = {'black': ((0, 0, 2), (1, 1, 2), (2, 3, 2), (1, 0, 1), (0, 1, 0))}
ANSWER = 15
VARIANTS = [{'black': ((0, 0, 2), (1, 1, 2), (2, 3, 2), (1, 0, 1))}]


def solve(black=((0, 0, 2), (1, 1, 2), (2, 3, 2), (1, 0, 1), (0, 1, 0))):
    near = set()
    for x, y, z in black:
        for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
            near |= {(x + a, y + b, z + c), (x - a, y - b, z - c)}
    return sum(0 <= x < 3 and 0 <= y < 4 and 0 <= z < 3 and (x, y, z) not in black for x, y, z in near)


def check(black=((0, 0, 2), (1, 1, 2), (2, 3, 2), (1, 0, 1), (0, 1, 0))):
    n = 0
    for cube in product(range(3), range(4), range(3)):
        d = [sum(abs(u - v) for u, v in zip(cube, b)) for b in black]
        n += 0 not in d and 1 in d
    return n

