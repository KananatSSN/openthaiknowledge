"""ข้อ 16 — 78.5 + 471 + 300 = 849.5.

``check`` adds the faces from a many-sided half circle; h is the height 30."""
from fractions import Fraction
from math import floor

PARAMS = {'h': 30}
ANSWER = 850
VARIANTS = [{'h': 20}]


def solve(h=30):
    return floor(Fraction(314, 100) * 25 + Fraction(314, 100) * 5 * h + 10 * h + Fraction(1, 2))


def check(h=30):
    pie = 3.14
    ends = 2 * (pie * 5 * 5) / 2
    round_side = pie * 10 / 2 * h
    flat = 10 * h
    return int(ends + round_side + flat + 0.5 + 1e-9)

