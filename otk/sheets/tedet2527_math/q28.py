"""ข้อ 28 — A = 2 and B = 3; 44 faces of 4 cm².

``check`` tries A and B and builds the solid; v is the volume 8 cm³ of a cube."""
from itertools import product

PARAMS = {'v': 8}
ANSWER = 176
VARIANTS = [{'v': 1}]


def solve(v=8):
    edge = next(e for e in range(1, 50) if e ** 3 == v)
    for a in range(1, 5):
        b = 5 - a
        front = [3, max(a, 1), max(1, 2, b)]
        side = [b, 2, max(3, a, 1)]
        if front == side and b > 0:
            H = [[3, a, 1], [0, 1, 2], [0, 0, b]]
            lines = H + [list(c) for c in zip(*H)]
            return edge ** 2 * (12 + sum(abs(p - q) for w in lines for p, q in zip([0] + w, w + [0])))
    return None


def check(v=8):
    found = set()
    edge = round(v ** (1 / 3))
    for a, b in product(range(1, 13), repeat=2):
        piles = {(0, 0): 3, (1, 0): a, (2, 0): 1, (1, 1): 1, (2, 1): 2, (2, 2): b}
        solid = {(x, y, z) for (x, y), k in piles.items() for z in range(k)}
        if len(solid) != 12:
            continue
        front = {(x, z) for x, y, z in solid}
        side = {(2 - y, z) for x, y, z in solid}
        if front == side:
            found.add(edge * edge * sum((x + i, y + j, z + k) not in solid for x, y, z in solid for i, j, k in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))))
    return found.pop() if len(found) == 1 else None

