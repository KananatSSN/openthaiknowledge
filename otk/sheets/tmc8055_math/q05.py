"""ข้อ 5 — 10 · CD = 12 · BC and CD + BC = 88 give CD = 48 and BC = 40, so the area is 480.

``check`` tries CD in steps; around is the perimeter 176."""
from fractions import Fraction

PARAMS = {'around': 176}
ANSWER = 480
VARIANTS = [{'around': 88}]


def solve(around=176):
    return Fraction(around, 2) / (Fraction(1, 10) + Fraction(1, 12))


def check(around=176):
    half = around // 2
    for cd in range(1, half):
        if 10 * cd == 12 * (half - cd):
            return 10 * cd

