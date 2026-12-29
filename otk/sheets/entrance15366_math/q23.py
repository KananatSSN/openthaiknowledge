"""ข้อ 23 — the corners (0, 4), (0, 5), (12/7, 17/7) and (5/3, 7/3) give P greatest, 15, at (0, 5).

``check`` scans the region in small steps."""
from fractions import Fraction as F

PARAMS = {'p': (2, 3)}
ANSWER = 5
VARIANTS = [{'p': (2, 1)}, {'p': (-1, -2)}]


def solve(p=(2, 3)):
    corners = ((0, 4), (0, 5), (F(12, 7), F(17, 7)), (F(5, 3), F(7, 3)))
    x, y = max(corners, key=lambda c: p[0] * c[0] + p[1] * c[1])
    return F(x) + y


def check(p=(2, 3)):
    n = 21
    best = max(((p[0] * x + p[1] * y, x + y) for x in range(0, 4 * n) for y in range(0, 6 * n)
                if x + y >= 4 * n and 3 * x + 2 * y <= 10 * n and 2 * x - y <= n))
    return F(best[1], n)
