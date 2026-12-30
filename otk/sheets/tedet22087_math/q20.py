"""ข้อ 20 — Front and back are 14 · 12 − 6 · 4 = 144 each; the outline is 52 cm long.

``check`` counts the outer faces of the unit cubes; d is the depth."""
from itertools import product

PARAMS = {'d': 12}
ANSWER = 912
VARIANTS = [{'d': 10}]


def solve(d=12):
    return 2 * (14 * 12 - 6 * 4) + 2 * (14 + 12) * d


def check(d=12):
    body = {(x, y, z) for x, y, z in product(range(14), range(d), range(12)) if x < 8 or z < 8}
    return sum((x + i, y + j, z + k) not in body for x, y, z in body for i, j, k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))

