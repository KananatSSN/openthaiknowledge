"""ข้อ 1.15 — tops show 81, the bottom 81, and layer k has sides 4k: 4(1 + … + 9) = 180; total 342.

The answer is the painted area. ``check`` builds the cubes and counts open faces."""

PARAMS = {'layers': 9}
ANSWER = 342
VARIANTS = [{'layers': 4}, {'layers': 6}, {'layers': 12}]
NOTE = 'Layers are stacked flush at one corner; any placement with each layer inside the one below gives the same area.'


def solve(layers=9):
    n = layers
    return 2 * n * n + 2 * n * (n + 1)


def check(layers=9):
    cubes = set()
    for z in range(layers):
        k = layers - z                                  # bottom layer is layers × layers
        off = (layers - k) // 2 if (layers - k) % 2 == 0 else 0
        for x in range(k):
            for y in range(k):
                cubes.add((x, y, z))
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]
    del off
    return sum(1 for c in cubes for d in dirs if (c[0] + d[0], c[1] + d[1], c[2] + d[2]) not in cubes)
