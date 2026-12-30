"""ข้อ 3 — Layers 6 to 3 hide 16, 9, 4 and 1 cubes.

``check`` looks at all six faces of every cube; n is the number of layers."""
PARAMS = {'n': 7}
ANSWER = 30
VARIANTS = [{'n': 6}]


def solve(n=7):
    return sum(k * k for k in range(1, n - 2))


def check(n=7):
    # half units: layer z has cubes with corners at z, z + 2, ... and side 2
    def solid(x, y, z):
        return 0 <= z < n and z <= x < 2 * n - z and z <= y < 2 * n - z


    hidden = 0
    for z in range(n):
        for x in range(z, 2 * n - z, 2):
            for y in range(z, 2 * n - z, 2):
                cells = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
                flat = all(solid(a, b, z - 1) and solid(a, b, z + 1) for a, b in cells)
                side = all(solid(x + a, y + i, z) and solid(x + i, y + a, z) for a in (-1, 2) for i in (0, 1))
                hidden += flat and side
    return hidden

