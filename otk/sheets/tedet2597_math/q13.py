"""ข้อ 13 — 5f/3 = 40 + 7f/5 gives f = 150.

``check`` runs step by step; h is the 40."""
from fractions import Fraction

PARAMS = {'h': 40}
ANSWER = 150
VARIANTS = [{'h': 24}]


def solve(h=40):
    return h * 15 // 4


def check(h=40):
    f = 0
    while Fraction(5, 3) * f < h + Fraction(7, 5) * f:
        f += 1
    return f

