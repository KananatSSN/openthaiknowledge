"""ข้อ 12 — 900 → 600 → 800.

``check`` gives the three girls times per word; s is the 900 words."""
from fractions import Fraction

PARAMS = {'s': 900}
ANSWER = 800
VARIANTS = [{'s': 720}]


def solve(s=900):
    return Fraction(s * 80, 120) * Fraction(200, 150)


def check(s=900):
    # per minute
    soyeon = Fraction(1)
    sujin, mirae = soyeon * 120 / 80, soyeon * 200 / 150
    return mirae * (s / sujin)

