"""ข้อ 8 — 12 squares of 2 cm; the outline has 20 sides.

``check`` walks through the picture row by row; s is the area."""
from math import isqrt

PARAMS = {'s': 48}
ANSWER = 40
VARIANTS = [{'s': 108}]


def solve(s=48):
    rows = ('..##', '####', '##..', '####')
    cells = {(x, y) for y, row in enumerate(rows) for x, c in enumerate(row) if c == '#'}
    sides = sum((x + a, y + b) not in cells for x, y in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    return sides * isqrt(s // len(cells))


def check(s=48):
    masks = (0, 3, 15, 12, 15, 0)
    count = sum(bin(m).count('1') for m in masks)
    sides = sum(bin(a ^ b).count('1') for a, b in zip(masks, masks[1:])) + sum(bin(m ^ (m << 1)).count('1') for m in masks)
    return next(k for k in range(1, 99) if k * k * count == s) * sides

