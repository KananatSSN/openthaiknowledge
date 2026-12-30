"""ข้อ 19 — 9.7% of 2,000.

``check`` divides back; n is the 2,000 values."""
from fractions import Fraction

PARAMS = {'n': 2000}
ANSWER = 194
VARIANTS = [{'n': 3000}]


def solve(n=2000):
    return Fraction(97 * n, 1000)


def check(n=2000):
    return next(k for k in range(n) if abs(k / n - 0.097) < 1e-12)

