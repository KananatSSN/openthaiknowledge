"""ข้อ 11 — x² + 1 > 0 and 2x − 1 − x² = −(x − 1)² ≤ 0, so the left side is x² + 1 − (x − 1)² = 2x: 2x = −5, x = −5/2.

The answer is x with |x² + 1| − |2x − 1 − x²| = c. ``check`` bisects on the original (increasing) function."""

from fractions import Fraction

PARAMS = {'c': -5}
ANSWER = Fraction(-5, 2)
VARIANTS = [{'c': 7}, {'c': 0}, {'c': -12}]


def solve(c=-5):
    return Fraction(c, 2)


def check(c=-5):
    f = lambda x: abs(x * x + 1) - abs(2 * x - 1 - x * x) - c
    lo, hi = -1e3, 1e3
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo
