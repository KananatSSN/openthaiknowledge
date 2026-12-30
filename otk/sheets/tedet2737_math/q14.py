"""ข้อ 14 — 33 parts are 11/12 of the whole.

``check`` works with angles; w is the whole weight."""
from fractions import Fraction

PARAMS = {'w': 30}
ANSWER = 5
VARIANTS = [{'w': 36}]


def solve(w=30):
    part = Fraction(330, 360) * w / (11 + 6 + 4 + 12)
    return 6 * part


def check(w=30):
    angle = Fraction(360 - 30, 11 + 6 + 4 + 2 * 6)
    return 6 * angle * w / 360

