"""ข้อ 8 — 80 cm in the ground, 2/7 of the length in water and 1.25 × 80 = 100 above it: 5/7 of the length is 180, so 252 cm.

The answer is the length. ``check`` tries lengths."""

from fractions import Fraction

PARAMS = {'ground': 80, 'water': (2, 7), 'k': (5, 4)}
ANSWER = 252
VARIANTS = [{'ground': 40}, {'water': (3, 7)}, {'k': (3, 2)}]


def solve(ground=80, water=(2, 7), k=(5, 4)):
    above = ground * Fraction(*k)
    v = (ground + above) / (1 - Fraction(*water))
    return int(v) if v.denominator == 1 else float(v)


def check(ground=80, water=(2, 7), k=(5, 4)):
    for L in range(1, 10 ** 4):
        if ground + Fraction(L * water[0], water[1]) + ground * Fraction(*k) == L:
            return L
    return None
