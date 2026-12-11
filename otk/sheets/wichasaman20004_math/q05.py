"""ข้อ 5 — the graph has vertex (3, −1) and passes (0, 2): 9a − 1 = 2, a = 1/3, so a + h + k = 1/3 + 3 − 1 = 7/3.

The answer is a + h + k. ``check`` fits a by bisection on the y-intercept."""

from fractions import Fraction

PARAMS = {'h': 3, 'k': -1, 'y0': 2}
ANSWER = Fraction(7, 3)
VARIANTS = [{'y0': 8}, {'h': -2, 'k': 4, 'y0': 0}, {'h': 1, 'k': 2, 'y0': -3}]


def solve(h=3, k=-1, y0=2):
    a = Fraction(y0 - k, h * h)
    return a + h + k


def check(h=3, k=-1, y0=2):
    lo, hi = -100.0, 100.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if a * h * h + k < y0 else (lo, a)
    return lo + h + k
