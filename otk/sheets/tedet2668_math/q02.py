"""ข้อ 2 — Five columns of three.

``check`` counts layer by layer; h is the height."""
PARAMS = {'h': 3}
ANSWER = 15
VARIANTS = [{'h': 4}]


def solve(h=3):
    return (3 + 2) * h


def check(h=3):
    cubes = {(0, y, z) for y in range(3) for z in range(h)} | {(x, 2, z) for x in range(3) for z in range(h)}
    return len(cubes)

