"""ข้อ 24 — 9 1/3 − 3 · 2 2/5 = 2 2/15 small glasses are 128 cm³.

``check`` tries the small glass; r is the rest in cm³."""
from fractions import Fraction

PARAMS = {'r': 128}
ANSWER = 560
VARIANTS = [{'r': 64}]


def solve(r=128):
    small = r / (Fraction(28, 3) - 3 * Fraction(12, 5))
    return small * Fraction(28, 3)


def check(r=128):
    for g in range(15, 9999, 15):
        if 3 * (g * 12 // 5) + r == g * 28 // 3:
            return g * 28 // 3

