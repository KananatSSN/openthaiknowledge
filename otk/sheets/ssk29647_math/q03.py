"""ข้อ 1.3 — 12² + y² = (x + 4)² with y = x + 2 gives 4x = 132: x = 33, y = 35 and 2x + y = 101.

The answer is 2x + y. ``check`` tries every x."""

from fractions import Fraction

PARAMS = {'ab': 12, 'd': 2, 'e': 4}
ANSWER = 101
VARIANTS = [{'ab': 8}, {'ab': 16}, {'d': 1, 'e': 3}]


def solve(ab=12, d=2, e=4):
    # ab² + (x + d)² = (x + e)²
    x = Fraction(ab * ab + d * d - e * e, 2 * (e - d))
    v = 2 * x + x + d
    return int(v) if v.denominator == 1 else float(v)


def check(ab=12, d=2, e=4):
    return next((3 * x + d for x in range(1, 10 ** 4) if ab * ab + (x + d) ** 2 == (x + e) ** 2), None)
