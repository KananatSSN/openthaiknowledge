"""ข้อ 1.10 — a block 4 cubes deep with column heights 1, 2, 3, 4, 3, 2, 1, painted on every outside face including the bottom: 14
cubes have exactly three painted faces.

The answer is the count. ``solve`` reasons column by column; ``check`` builds the cubes and counts open faces."""

PARAMS = {'heights': (1, 2, 3, 4, 3, 2, 1), 'depth': 4}
ANSWER = 14
VARIANTS = [{'depth': 3}, {'heights': (1, 2, 3, 2, 1)}, {'heights': (2, 3, 4, 3, 2), 'depth': 5}]
NOTE = 'The solid is read by eye from a low-resolution picture, as the transcript describes it.'


def solve(heights=(1, 2, 3, 4, 3, 2, 1), depth=4):
    n = 0
    H = (0,) + tuple(heights) + (0,)
    for x in range(1, len(H) - 1):
        for y in range(depth):
            for z in range(H[x]):
                f = (y == 0) + (y == depth - 1) + (z >= H[x - 1]) + (z >= H[x + 1]) + (z == H[x] - 1) + (z == 0)
                n += f == 3
    return n


def check(heights=(1, 2, 3, 4, 3, 2, 1), depth=4):
    cubes = {(x, y, z) for x, h in enumerate(heights) for y in range(depth) for z in range(h)}
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    return sum(1 for c in cubes if sum((c[0] + d[0], c[1] + d[1], c[2] + d[2]) not in cubes for d in dirs) == 3)
