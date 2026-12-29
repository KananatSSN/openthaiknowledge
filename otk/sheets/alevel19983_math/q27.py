"""ข้อ 27 — p divides x³ − 3x² + 2x − 6 and x³ + x² + 2x + 2, so it divides their difference 4x² + 8: p(x) = x² + 2, p(3) = 11.

``m`` is the coefficient 2 of x in both cubics. ``check`` divides by every small quadratic."""
from fractions import Fraction

PARAMS = {'m': 2, 'r1': 1, 'r2': -5, 'at': 3}
ANSWER = 11
VARIANTS = [{'at': 5}, {'m': 3, 'r1': 4, 'r2': -6}, {'m': 5, 'r1': 10, 'r2': -8, 'at': 2}]


def solve(m=2, r1=1, r2=-5, at=3):
    return at ** 2 + Fraction(2 + r1 - r2, 4)


def check(m=2, r1=1, r2=-5, at=3):
    def remainder(b, c, u, v):                   # x³ + bx² + mx + c by x² + ux + v
        k = b - u
        return (m - v - k * u, c - k * v)
    u, v = next((u, v) for u in range(-12, 13) for v in range(-12, 13)
                if remainder(-3, -5, u, v) == (0, r1) and remainder(1, -3, u, v) == (0, r2))
    return at * at + u * at + v
