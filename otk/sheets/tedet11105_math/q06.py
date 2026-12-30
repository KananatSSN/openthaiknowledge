"""ข้อ 6 — 20 of 40 squares.

``check`` counts the white squares; r lists the shaded rectangles (left, top, width, height)."""
from fractions import Fraction

PARAMS = {'r': [(0, 1, 4, 2), (0, 4, 2, 1), (4, 0, 1, 2), (6, 0, 2, 2), (4, 4, 4, 1)]}
ANSWER = 5
VARIANTS = [{'r': [(0, 1, 4, 2), (0, 4, 2, 1), (4, 0, 1, 2), (6, 0, 2, 2)]}]


def solve(r=[(0, 1, 4, 2), (0, 4, 2, 1), (4, 0, 1, 2), (6, 0, 2, 2), (4, 4, 4, 1)]):
    return Fraction(40 - sum(w * h for _, _, w, h in r), 40) * 10


def check(r=[(0, 1, 4, 2), (0, 4, 2, 1), (4, 0, 1, 2), (6, 0, 2, 2), (4, 4, 4, 1)]):
    white = {(x, y) for x in range(8) for y in range(5)}
    for a, b, w, h in r:
        white -= {(x, y) for x in range(a, a + w) for y in range(b, b + h)}
    return len(white) / 4

