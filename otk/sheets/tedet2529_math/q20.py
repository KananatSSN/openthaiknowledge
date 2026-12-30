"""ข้อ 20 — 96 faces of 4 cm².

``check`` builds the solid from the 42 cubes; k is the height of the front left pile."""
PARAMS = {'k': 3}
ANSWER = 384
VARIANTS = [{'k': 4}]


def solve(k=3):
    H = [[k, 2, 1, 2], [4, 3, 2, 1], [4, 2, 2, 2], [4, 4, 3, 3]]
    lines = H + [list(c) for c in zip(*H)]
    sides = sum(abs(a - b) for v in lines for a, b in zip([0] + v, v + [0]))
    return 4 * (2 * 16 + sides)


def check(k=3):
    H = [[k, 2, 1, 2], [4, 3, 2, 1], [4, 2, 2, 2], [4, 4, 3, 3]]
    solid = {(r, c, z) for r in range(4) for c in range(4) for z in range(H[r][c])}
    steps = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    return 2 * 2 * sum((r + a, c + b, z + d) not in solid for r, c, z in solid for a, b, d in steps)

