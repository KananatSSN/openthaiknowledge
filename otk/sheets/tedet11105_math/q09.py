"""ข้อ 9 — The outline has 26 sides of a square.

``check`` counts the outline in half sides; p is the perimeter."""
from fractions import Fraction

PARAMS = {'p': 104}
ANSWER = 16
VARIANTS = [{'p': 130}]


def solve(p=104):
    # 15 squares; touching: 1 + 5 + 1 + 1 beside each other, 3 + 3 + 3 above each other
    sides = 4 * 15 - 2 * (8 + 9)
    return Fraction(p, sides) ** 2


def check(p=104):
    half = set()
    for y, starts in enumerate(((1, 3, 9), (0, 2, 4, 6, 8, 10), (1, 3, 9), (1, 3, 9))):
        for s in starts:
            half |= {(s + a, 2 * y + b) for a in range(2) for b in range(2)}
    border = sum((x + a, y + b) not in half for x, y in half for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    side = 2 * p / border
    return side * side

