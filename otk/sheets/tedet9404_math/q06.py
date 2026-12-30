"""ข้อ 6 — 64, 72 and 63.

``check`` counts the cubes; b lists the boxes."""
PARAMS = {'b': [(4, 4, 4), (3, 6, 4), (3, 7, 3)]}
ANSWER = 72
VARIANTS = [{'b': [(4, 4, 5), (3, 6, 4), (3, 7, 3)]}]


def solve(b=[(4, 4, 4), (3, 6, 4), (3, 7, 3)]):
    return max(x * y * z for x, y, z in b)


def check(b=[(4, 4, 4), (3, 6, 4), (3, 7, 3)]):
    best = 0
    for x, y, z in b:
        layers = [y] * x
        best = max(best, sum(sum(layers) for _ in range(z)))
    return best

