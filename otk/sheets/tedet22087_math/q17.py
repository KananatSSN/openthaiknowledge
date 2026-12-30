"""ข้อ 17 — 504 ÷ 9 ÷ 8 = 7 cm; 2(56 + 63 + 72).

``check`` counts the outer faces of the unit cubes; v is the volume."""
from itertools import product

PARAMS = {'v': 504}
ANSWER = 382
VARIANTS = [{'v': 432}]


def solve(v=504):
    a = v // 72
    return 2 * (8 * 9 + 8 * a + 9 * a)


def check(v=504):
    a = next(x for x in range(1, v) if 72 * x == v)
    box = set(product(range(a), range(8), range(9)))
    return sum((x + i, y + j, z + k) not in box for x, y, z in box for i, j, k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)))

