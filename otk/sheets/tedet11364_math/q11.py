"""ข้อ 11 — 6 faces on top and 22 at the sides.

``check`` builds the solid of cubes; h is the height 3 of the middle."""
PARAMS = {'h': 3}
ANSWER = 28
VARIANTS = [{'h': 4}]


def solve(h=3):
    tops = 6
    sides = 4 * (h - 1) + 3 + 3 + 3 + 2 + 3
    return tops + sides


def check(h=3):
    piles = {(0, 0): h, (-1, 0): 1, (0, -1): 1, (0, 1): 1, (1, 0): 1, (2, 0): 1}
    solid = {(x, y, z) for (x, y), k in piles.items() for z in range(k)}
    n = 0
    for x, y, z in solid:
        for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            n += (x + a, y + b, z + c) not in solid and z + c >= 0
    return n

