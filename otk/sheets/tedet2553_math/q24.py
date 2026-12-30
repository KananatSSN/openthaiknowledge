"""ข้อ 24 — x/3 + 30 + (2x/3 − 30)/4 = 3x/5.

``check`` tries the numbers of pages; p is the 30 pages."""
from fractions import Fraction

PARAMS = {'p': 30}
ANSWER = 225
VARIANTS = [{'p': 40}]


def solve(p=30):
    return Fraction(3 * p, 4) / (Fraction(3, 5) - Fraction(1, 3) - Fraction(1, 6))


def check(p=30):
    for x in range(15, 5000, 15):
        left = x - x // 3 - p
        if left > 0 and 4 * (x * 3 // 5 - x // 3 - p) == left:
            return x
    return None

