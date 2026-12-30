"""ข้อ 13 — 21 telephones are visible, so the hidden bars hold 8, 14 and 7: 15 of 50.

``check`` fills the hidden bars; n is the 50."""
from fractions import Fraction

PARAMS = {'n': 50}
ANSWER = 30
VARIANTS = [{'n': 79}]


def solve(n=50):
    return Fraction(100 * ((n - 21) * 7 // 29 + 8), n)


def check(n=50):
    for c in range(1, n):
        b = 2 * c
        if 4 * b % 7 == 0 and 3 + 4 + 6 + 4 * b // 7 + b + c + 5 + 3 == n:
            return Fraction(100 * (c + 5 + 3), n)
    return None

