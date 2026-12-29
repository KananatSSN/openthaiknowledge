"""ข้อ 3 — With y = √(7 + x), x² = 7 − y and y² = 7 + x give y = x + 1 and x² + x = 6: x = 2, x² = 4.

``check`` bisects the printed equation."""
from math import sqrt

PARAMS = {'c': 7}
ANSWER = 4
VARIANTS = [{'c': 13}]


def solve(c=7):
    return ((-1 + sqrt(1 + 4 * (c - 1))) / 2) ** 2


def check(c=7):
    lo, hi = 0.0, sqrt(c)
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if sqrt(c - sqrt(c + x)) > x else (lo, x)
    return lo * lo
