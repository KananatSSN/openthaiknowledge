"""ข้อ 22 — 3s³ + 1.5s² = 4 · 6 · s², so s = 7.5.

``check`` tries the edges in steps of 0.5 cm; h is the 6 cm."""
from fractions import Fraction

PARAMS = {'h': 6}
ANSWER = 225
VARIANTS = [{'h': 3}]


def solve(h=6):
    s = (4 * h - Fraction(3, 2)) / 3
    return 4 * s * s


def check(h=6):
    for k in range(1, 100):
        s = Fraction(k, 2)
        if 3 * s * s * s + s * s * Fraction(3, 2) == 4 * s * s * h and s > h:
            return 4 * s * s
    return None

