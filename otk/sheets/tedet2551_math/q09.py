"""ข้อ 9 — 220 is two fifths of 550.

``check`` tries the numbers of apples; s is the 300 sold."""
from fractions import Fraction

PARAMS = {'s': 300}
ANSWER = 250
VARIANTS = [{'s': 200}]


def solve(s=300):
    return Fraction(5 * (s - 80), 2) - s


def check(s=300):
    return next(n - s for n in range(5, 5000, 5) if n * 2 // 5 + 25 + 55 == s)

