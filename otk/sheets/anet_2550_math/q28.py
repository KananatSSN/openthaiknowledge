"""ข้อ 28 — in powers of 2 and 3: 2x + 1 + (2x + 2)·1.59 = 4x + 2x·1.59, so 2x = 1 + 3.18 and x = 2.09.

1.59 is ``t``; the exact logarithm would give 2.08. ``check`` uses bisection."""
from fractions import Fraction

PARAMS = {'t': Fraction(159, 100)}
ANSWER = Fraction(209, 100)
VARIANTS = [{'t': Fraction(158, 100)}, {'t': 1}, {'t': 2}]


def solve(t):
    return Fraction(1, 2) + t


def check(t):
    left = lambda x: 2 * x + 1 + (2 * x + 2) * float(t)
    right = lambda x: 2 * x * (2 + float(t))
    lo, hi = -100.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if left(x) > right(x) else (lo, x)
    return lo
