"""ข้อ 24 — 18 pieces of 50 g for 49 baht, then 20 of 45 g for 54 baht.

``check`` compares prices of a gram; g is the weight."""
from fractions import Fraction

PARAMS = {'g': 900}
ANSWER = 198
VARIANTS = [{'g': 450}]


def solve(g=900):
    piece = 10 * 100 // 20
    return g // (piece * 9 // 10) * (49 + 5) - g // piece * 49


def check(g=900):
    return g * (Fraction(54, 45) - Fraction(49, 50))

