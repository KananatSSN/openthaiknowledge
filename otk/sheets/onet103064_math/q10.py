"""ข้อ 10 — 220 for the large half circle and 110 for each small one: 440.

``check`` adds the arcs; d is the 140."""
from fractions import Fraction

PARAMS = {'d': 140}
ANSWER = 440
VARIANTS = [{'d': 210}]


def solve(d=140):
    return 22 * d // 7


def check(d=140):
    half = Fraction(22, 7) / 2
    return half * d + half * Fraction(d, 2) + half * Fraction(d, 2)

