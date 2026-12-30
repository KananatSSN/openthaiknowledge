"""ข้อ 30 — A layer of width w has 5w − 3 pairs, together 224, and 3 · 36 = 108 lie between the layers.

``check`` builds the pile and counts the neighbours; n is the number of layers."""
PARAMS = {'n': 7}
ANSWER = 332
VARIANTS = [{'n': 4}]


def solve(n=7):
    return 5 * n * n - 3 * n + 3 * (n - 1) ** 2


def check(n=7):
    cubes = {(x, y, z) for z in range(n) for x in range(z - n + 1, n - z) for y in range(3)}
    return sum((x + a, y + b, z + c) in cubes for x, y, z in cubes for a, b, c in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
