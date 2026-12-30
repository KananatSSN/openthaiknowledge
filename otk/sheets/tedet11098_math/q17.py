"""ข้อ 17 — 8 cubes of side 3 with 7 joints: (48 − 14) · 9.

``check`` counts the free faces; v is the volume 216."""
PARAMS = {'v': 216}
ANSWER = 306
VARIANTS = [{'v': 512}]


def solve(v=216):
    side = round((v / 8) ** (1 / 3))
    return (48 - 2 * 7) * side * side


def check(v=216):
    cubes = {(0, 0, z) for z in range(4)} | {(1, 0, 2), (-1, 0, 2), (0, 1, 2), (0, -1, 2)}
    free = sum((x + a, y + b, z + c) not in cubes for x, y, z in cubes for a, b, c in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))
    side = next(s for s in range(1, 50) if s ** 3 * len(cubes) == v)
    return free * side * side

