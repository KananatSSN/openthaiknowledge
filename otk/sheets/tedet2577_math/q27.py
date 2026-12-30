"""ข้อ 27 — a = 160 and b = 240; (3200 + 40 · 40)/40.

``check`` tries the daily amounts; s is the 3200."""
from fractions import Fraction

PARAMS = {'s': 3200}
ANSWER = 120
VARIANTS = [{'s': 1600}]


def solve(s=3200):
    a = Fraction(4, 3) * (Fraction(s, 16) - Fraction(s, 40))
    return Fraction(s, 40) + a / 4


def check(s=3200):
    for a in range(1, 2000):
        b = Fraction(s + 40 * a, 40)
        if s + 16 * Fraction(a, 4) == 16 * b:
            return (s + 40 * Fraction(a, 4)) / 40
    return None

