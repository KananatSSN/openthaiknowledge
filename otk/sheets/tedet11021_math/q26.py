"""ข้อ 26 — The two sides are 34 together.

``check`` tries the height; p is the length around."""
from fractions import Fraction

PARAMS = {'p': 168}
ANSWER = 136
VARIANTS = [{'p': 172}]


def solve(p=168):
    return 4 * (Fraction(p, 2) - 50)


def check(p=168):
    h = next(h for h in range(7, 200) if 50 + h + 50 + h == p)
    a, b = 6, h - 6
    return a + a + a + a + b + b + b + b

