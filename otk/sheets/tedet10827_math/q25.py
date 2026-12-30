"""ข้อ 25 — The edge has 68 sides, and 2k columns give 8k + 4 sides.

``check`` lays the hexagons; p is the 476 cm."""
from fractions import Fraction

PARAMS = {'p': 476}
ANSWER = 24
VARIANTS = [{'p': 196}]


def solve(p=476):
    n = Fraction(p, 7)
    if (n - 4) % 8 == 0:
        return 3 * (n - 4) / 8                   # as many columns with one as with two
    return 3 * (n - 6) / 8 + 1 if (n - 6) % 8 == 0 else None


def check(p=476):
    cells = set()
    for column in range(200):
        cells |= {(column, 0)} if column % 2 == 0 else {(column, 1), (column, -1)}
        edge = sum((x + a, y + b) not in cells for x, y in cells for a, b in ((0, 2), (0, -2), (1, 1), (1, -1), (-1, 1), (-1, -1)))
        if 7 * edge == p:
            return len(cells)
    return None

