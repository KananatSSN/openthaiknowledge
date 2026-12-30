"""ข้อ 24 — 225 rectangles without the 55 squares.

``check`` lists the rectangles; n is the 5."""
from math import comb

PARAMS = {'n': 5}
ANSWER = 170
VARIANTS = [{'n': 4}]


def solve(n=5):
    return comb(n + 1, 2) ** 2 - n * (n + 1) * (2 * n + 1) // 6


def check(n=5):
    return sum(b - a != d - c for a in range(n) for b in range(a + 1, n + 1) for c in range(n) for d in range(c + 1, n + 1))

