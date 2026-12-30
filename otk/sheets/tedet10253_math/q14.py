"""ข้อ 14 — 400 + 225 + 32.

``check`` works for a gram of the sweet; w is the weight."""
from fractions import Fraction

PARAMS = {'w': 200}
ANSWER = 657
VARIANTS = [{'w': 400}]


def solve(w=200):
    return 4 * Fraction(w, 2) + 9 * Fraction(w, 8) + 4 * Fraction(w, 25)


def check(w=200):
    # 200 parts: 100, 25 and 8 of them
    return w * (4 * 100 + 9 * 25 + 4 * 8) / 200

