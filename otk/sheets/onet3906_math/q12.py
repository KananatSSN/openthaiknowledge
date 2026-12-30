"""ข้อ 12 — Water 150 g, milk 150 · 8/5 = 240 g.

``check`` joins the ratios to 50 : 15 : 24; f is the 500."""
from fractions import Fraction

PARAMS = {'f': 500}
ANSWER = 240
VARIANTS = [{'f': 750}]


def solve(f=500):
    return f * 3 // 10 * 8 // 5


def check(f=500):
    part = Fraction(f, 50)
    assert part * 15 == Fraction(3 * f, 10)
    return 24 * part

