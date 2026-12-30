"""ข้อ 9 — 0.38 · 7 · 0.35 = 0.931 tonnes.

``check`` adds day by day in grams; d is the 7 days."""
from fractions import Fraction

PARAMS = {'d': 7}
ANSWER = 931
VARIANTS = [{'d': 5}]


def solve(d=7):
    return Fraction(38, 100) * d * Fraction(35, 100) * 1000


def check(d=7):
    grams = 0
    for _ in range(d):
        grams += 380000 * 35 // 100
    return Fraction(grams, 1000)

