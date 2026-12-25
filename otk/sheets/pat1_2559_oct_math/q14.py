"""ข้อ 14 — the corners are (0, 8), (1, 5), (2, 4) and (10, 0); P is 40, 29, 28, 40, least 28.

The objective is px + qy with p, q > 0. ``check`` takes the lowest allowed y at each x."""
from fractions import Fraction

PARAMS = {'p': 4, 'q': 5}
ANSWER = 28
VARIANTS = [{'p': 1, 'q': 3}, {'p': 7, 'q': 2}, {'p': 5, 'q': 1}]


def solve(p, q):
    return min(p * x + q * y for x, y in ((0, 8), (1, 5), (2, 4), (10, 0)))


def check(p, q):
    best = None
    for k in range(0, 2001):
        x = Fraction(k, 100)
        y = max(Fraction(10 - x) / 2, 6 - x, 8 - 3 * x, 0)
        value = p * x + q * y
        best = value if best is None else min(best, value)
    return best
