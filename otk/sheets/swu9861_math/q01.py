"""ข้อ 1 — 2x/(x + y) = 2026/2569 gives 3112x = 2026y, so x/y = 1013/1556 and 2a − b = 470.

The answer is 2a − b. ``check`` scales y and solves for x exactly."""

from fractions import Fraction

PARAMS = {'p': 2026, 'q': 2569}
ANSWER = 470
VARIANTS = [{'p': 2025}, {'q': 2570}, {'p': 3, 'q': 5}]


def solve(p=2026, q=2569):
    r = Fraction(p, 2 * q - p)
    return 2 * r.numerator - r.denominator


def check(p=2026, q=2569):
    y = Fraction(1)
    x = Fraction(p, q) * y / (2 - Fraction(p, q))
    assert 2 * x / (x + y) == Fraction(p, q)
    r = x / y
    return 2 * r.numerator - r.denominator
