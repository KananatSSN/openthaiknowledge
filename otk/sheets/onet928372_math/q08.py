"""ข้อ 8 — The half figure has the boundary 22, of which 6 lie on the axis: 2 · 16 = 32.

``check`` mirrors the squares and counts the sides; h is the height of the column at the axis."""
PARAMS = {'h': 6}
ANSWER = 32
VARIANTS = [{'h': 8}]


def solve(h=6):
    return 2 * (2 * (5 + h) - h)


def check(h=6):
    left = {(1, r) for r in range(1, h + 1)} | {(c, r) for c in (2, 3) for r in (3, 4, 5)} | {(4, 4), (5, 4)}
    cells = left | {(1 - c, r) for c, r in left}
    return sum((c + a, r + b) not in cells for c, r in cells for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))

