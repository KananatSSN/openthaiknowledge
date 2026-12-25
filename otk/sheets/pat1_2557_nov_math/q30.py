"""ข้อ 30 — A = 2C − B = C − D and D = A + C − B = A − D, so A = 2D, C = 3D, B = 4D: D < A < C < B.

The last condition is A = mC − B. The answer is (A, B, C) for D = 1. ``check`` searches halves."""
from fractions import Fraction

PARAMS = {'m': 2}
ANSWER = (2, 4, 3)
VARIANTS = [{'m': Fraction(3, 2)}, {'m': 3}, {'m': 4}]


def solve(m):
    C = Fraction(3) / (m - 1)
    return 2, C + 1, C


def check(m):
    R = [Fraction(k, 2) for k in range(1, 20)]
    fits = [(a, b, c) for a in R for b in R for c in R if b == c + 1 and 1 == a + c - b and a == m * c - b]
    return fits[0] if len(fits) == 1 else None
