"""ข้อ 19 — C(4, 2)·C(7, 2) = 126 rectangles less 18 + 10 + 4 = 32 squares leaves 94.

``check`` places every rectangle on the grid."""
from math import comb

PARAMS = {'rows': 3, 'cols': 6}
ANSWER = 94
VARIANTS = [{'cols': 5}, {'rows': 4}, {'rows': 2, 'cols': 9}]


def solve(rows=3, cols=6):
    squares = sum((rows - k) * (cols - k) for k in range(min(rows, cols)))
    return comb(rows + 1, 2) * comb(cols + 1, 2) - squares


def check(rows=3, cols=6):
    return sum(b - t != r - s for t in range(rows) for b in range(t + 1, rows + 1)
               for s in range(cols) for r in range(s + 1, cols + 1))
